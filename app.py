import sys
import os
import importlib.util
from flask import Flask, render_template, jsonify
from stable_baselines3 import PPO

# Load CarEnv directly from file to avoid import conflicts
module_path = os.path.join(os.path.dirname(__file__), 'env', 'car_env.py')
spec = importlib.util.spec_from_file_location("car_env", module_path)
car_env_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(car_env_module)
CarEnv = car_env_module.CarEnv

app = Flask(__name__)

env = CarEnv()

try:
    model = PPO.load("model/ppo_car")
except:
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict')
def predict():

    if model is None:
        return jsonify({
            "error": "Model not trained"
        })

    obs, _ = env.reset()

    results = []

    for _ in range(200):

        action, _ = model.predict(obs)

        obs, reward, done, _, _ = env.step(action)

        results.append({
            "x": float(obs[0]),
            "y": float(obs[1]),
            "speed": float(obs[2]),
            "angle": float(obs[3]),
            "reward": float(reward)
        })

        if done:
            break

    return jsonify(results)

if __name__ == '__main__':
    app.run(debug=True)