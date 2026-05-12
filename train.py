import sys
import os
import importlib.util
from stable_baselines3 import PPO

# Load CarEnv directly from file to avoid import conflicts
module_path = os.path.join(os.path.dirname(__file__), 'env', 'car_env.py')
spec = importlib.util.spec_from_file_location("car_env", module_path)
car_env_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(car_env_module)
CarEnv = car_env_module.CarEnv

env = CarEnv()

model = PPO(
    "MlpPolicy",
    env,
    verbose=1,
    learning_rate=0.0003,
    n_steps=2048,
    batch_size=64,
)

model.learn(total_timesteps=200000)

model.save("model/ppo_car")

print("Training Complete")