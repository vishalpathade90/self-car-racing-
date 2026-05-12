const canvas = document.getElementById('gameCanvas');
const ctx = canvas.getContext('2d');

const carImage = new Image();

carImage.src = "/static/car.png";

function drawTrack(){

    ctx.fillStyle = "#111827";

    ctx.fillRect(0,0,canvas.width,canvas.height);

    ctx.strokeStyle = "#ffffff";

    ctx.lineWidth = 5;

    ctx.strokeRect(50,50,900,420);

    ctx.setLineDash([20,20]);

    ctx.beginPath();

    ctx.moveTo(500,50);

    ctx.lineTo(500,470);

    ctx.stroke();

    ctx.setLineDash([]);
}

let x = 150;
let y = 250;

let angle = 0;

function animate(){

    ctx.clearRect(0,0,canvas.width,canvas.height);

    drawTrack();

    ctx.save();

    ctx.translate(x,y);

    ctx.rotate(angle * Math.PI / 180);

    ctx.drawImage(
        carImage,
        -45,
        -25,
        90,
        50
    );

    ctx.restore();

    x += 1.5;

    angle += 0.2;

    if(x > 850){
        x = 150;
    }

    requestAnimationFrame(animate);
}

carImage.onload = () => {

    animate();

};