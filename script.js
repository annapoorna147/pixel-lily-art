const canvas = document.getElementById("flowerCanvas");
const ctx = canvas.getContext("2d");

let bloom = 0;
let animationFrame;

const pixel = 8;

function drawPixel(x, y, color, size = pixel) {
    ctx.fillStyle = color;
    ctx.fillRect(
        Math.round(x / pixel) * pixel,
        Math.round(y / pixel) * pixel,
        size,
        size
    );
}

function drawStem() {
    for (let y = 320; y < 590; y += pixel) {
        const x = 300 + Math.sin(y * 0.018) * 25;

        drawPixel(x, y, "#397b40");
        drawPixel(x + 8, y, "#285c32");
    }

    // Leaves
    for (let i = 0; i < 2; i++) {
        const direction = i === 0 ? -1 : 1;
        const startY = 430 + i * 65;

        for (let j = 0; j < 10; j++) {
            const x = 300 + direction * j * 9;
            const y = startY - j * 4;

            drawPixel(x, y, j % 2 ? "#4e984d" : "#286a38");
            drawPixel(x, y + 8, "#25572e");
        }
    }
}

function drawPetal(angle, scale, color) {
    const cx = 300;
    const cy = 270;

    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(angle);

    const length = 120 * scale * bloom;
    const width = 48 * scale * bloom;

    for (let y = -length; y < 0; y += pixel) {
        const progress = Math.abs(y) / length;
        const halfWidth = width * Math.sin(progress * Math.PI) + 5;

        for (let x = -halfWidth; x < halfWidth; x += pixel) {
            let shade = color;

            if (Math.abs(x) < 12) shade = "#f6a5b6";
            if (Math.random() > 0.92) shade = "#9e1748";

            drawPixel(x, y, shade);
        }
    }

    ctx.restore();
}

function drawStamens() {
    const colors = ["#f5a623", "#ffcc43"];

    for (let i = 0; i < 5; i++) {
        const angle = (i - 2) * 0.35;

        const x = 300 + Math.sin(angle) * 45;
        const y = 265 - Math.cos(angle) * 35;

        ctx.strokeStyle = "#e5b72e";
        ctx.lineWidth = 4;

        ctx.beginPath();
        ctx.moveTo(300, 275);
        ctx.lineTo(x, y);
        ctx.stroke();

        drawPixel(x, y, colors[i % 2], 12);
    }
}

function drawFlower() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);

    // Background
    ctx.fillStyle = "#08060c";
    ctx.fillRect(0, 0, canvas.width, canvas.height);

    drawStem();

    const petals = [
        [-1.1, 1.0],
        [-0.55, 0.9],
        [0, 1.1],
        [0.55, 0.9],
        [1.1, 1.0],
        [Math.PI, 0.85]
    ];

    petals.forEach(([angle, scale], index) => {
        drawPetal(
            angle,
            scale,
            index % 2 === 0 ? "#ed3976" : "#d92465"
        );
    });

    drawStamens();

    // Pixel sparkles
    for (let i = 0; i < 25; i++) {
        const x = 130 + Math.random() * 340;
        const y = 100 + Math.random() * 350;

        if (Math.random() > 0.6) {
            drawPixel(x, y, "#ffffff", 4);
        }
    }
}

function animate() {
    if (bloom < 1) {
        bloom += 0.012;
        drawFlower();
        animationFrame = requestAnimationFrame(animate);
    } else {
        bloom = 1;
        drawFlower();
    }
}

document.getElementById("bloomBtn").addEventListener("click", () => {
    cancelAnimationFrame(animationFrame);
    bloom = 0;
    animate();
});

document.getElementById("resetBtn").addEventListener("click", () => {
    cancelAnimationFrame(animationFrame);
    bloom = 0.2;
    drawFlower();
});

drawFlower();
animate();

// Ambient magical sparkles
for (let i = 0; i < 35; i++) {
  const sparkle = element("circle", {
    cx: 80 + Math.random() * 540,
    cy: 70 + Math.random() * 540,
    r: 1 + Math.random() * 2,
    class: "sparkle",
    style: `animation-delay:${Math.random() * 4}s`
  });
}

// Automatically falling petals
function createAmbientPetal() {
  const x = 70 + Math.random() * 560;
  const y = 50 + Math.random() * 100;

  const petal = element("path", {
    d: `M ${x} ${y} q 15 -12 27 2 q -13 15 -27 -2`,
    class: "ambient-petal"
  });

  petal.style.animationDelay = `${Math.random() * 2}s`;

  petal.addEventListener("animationend", () => petal.remove());
}

setInterval(createAmbientPetal, 1800);
