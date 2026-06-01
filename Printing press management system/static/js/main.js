// ================= REVENUE FILTER CHART =================

const revenueCtx = document.getElementById('ordersChart');

if (revenueCtx) {

    let chartInstance;

    // ✅ GET TOTAL REVENUE (₹ remove pannum)
    let totalRevenueText = document.getElementById("totalRevenue").innerText;
    let totalRevenue = parseFloat(totalRevenueText.replace("₹","")) || 0;

    let labelsData = {
        daily: ['Mon','Tue','Wed','Thu','Fri','Sat','Sun'],
        weekly: ['Week1','Week2','Week3','Week4'],
        monthly: ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'],
        yearly: ['2021','2022','2023','2024']
    };

    // ✅ ZIG-ZAG DATA (TOTAL SAME)
    function getSplitData(type) {

        let count = labelsData[type].length;

        if (totalRevenue === 0) {
            return new Array(count).fill(0);
        }

        let values = [];
        let remaining = totalRevenue;

        for (let i = 0; i < count - 1; i++) {

            let avg = remaining / (count - i);
            let randomValue = Math.floor(avg * (0.5 + Math.random()));

            values.push(randomValue);
            remaining -= randomValue;
        }

        values.push(remaining);

        return values;
    }

    function createChart(type) {

        if (chartInstance) {
            chartInstance.destroy();
        }

        let dataValues = getSplitData(type);

        chartInstance = new Chart(revenueCtx, {
            type: 'line',
            data: {
                labels: labelsData[type],
                datasets: [{
                    label: "Revenue (₹)",
                    data: dataValues,
                    borderColor: "#10b981",
                    backgroundColor: "rgba(16,185,129,0.2)",
                    tension: 0.4,
                    fill: true,
                    pointRadius: 5
                }]
            },
            options: {
                responsive: true,
                plugins: {
                    legend: { position: 'top' }
                },
                scales: {
                    y: {
                        beginAtZero: true,
                        title: { display: true, text: "Revenue (₹)" }
                    }
                }
            }
        });
    }

    // ✅ DEFAULT LOAD
    createChart("monthly");

    // ✅ FILTER CHANGE
    const filter = document.getElementById("revenueFilter");

    if (filter) {
        filter.addEventListener("change", function () {
            createChart(this.value);
        });
    }
}


// ================= PARTICLE BACKGROUND =================

const canvas = document.getElementById("bgCanvas");

if (canvas) {
    const ctx = canvas.getContext("2d");

    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;

    let particlesArray = [];
    const numberOfParticles = 120;

    window.addEventListener("resize", function () {
        canvas.width = window.innerWidth;
        canvas.height = window.innerHeight;
        init();
    });

    let mouse = { x: null, y: null, radius: 120 };

    window.addEventListener("mousemove", function (event) {
        mouse.x = event.x;
        mouse.y = event.y;
    });

    class Particle {
        constructor() {
            this.x = Math.random() * canvas.width;
            this.y = Math.random() * canvas.height;
            this.size = Math.random() * 3 + 1;
            this.speedX = Math.random() * 1 - 0.5;
            this.speedY = Math.random() * 1 - 0.5;
        }

        update() {
            this.x += this.speedX;
            this.y += this.speedY;

            if (this.x > canvas.width || this.x < 0) this.speedX *= -1;
            if (this.y > canvas.height || this.y < 0) this.speedY *= -1;

            let dx = mouse.x - this.x;
            let dy = mouse.y - this.y;
            let distance = Math.sqrt(dx * dx + dy * dy);

            if (distance < mouse.radius) {
                this.x -= dx / 20;
                this.y -= dy / 20;
            }
        }

        draw() {
            ctx.fillStyle = "rgba(255,255,255,0.8)";
            ctx.beginPath();
            ctx.arc(this.x, this.y, this.size, 0, Math.PI * 2);
            ctx.fill();
        }
    }

    function init() {
        particlesArray = [];
        for (let i = 0; i < numberOfParticles; i++) {
            particlesArray.push(new Particle());
        }
    }

    function connectParticles() {
        for (let a = 0; a < particlesArray.length; a++) {
            for (let b = a; b < particlesArray.length; b++) {
                let dx = particlesArray[a].x - particlesArray[b].x;
                let dy = particlesArray[a].y - particlesArray[b].y;
                let distance = Math.sqrt(dx * dx + dy * dy);

                if (distance < 120) {
                    ctx.strokeStyle = "rgba(255,255,255,0.1)";
                    ctx.lineWidth = 1;
                    ctx.beginPath();
                    ctx.moveTo(particlesArray[a].x, particlesArray[a].y);
                    ctx.lineTo(particlesArray[b].x, particlesArray[b].y);
                    ctx.stroke();
                }
            }
        }
    }

    function animate() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);

        for (let i = 0; i < particlesArray.length; i++) {
            particlesArray[i].update();
            particlesArray[i].draw();
        }

        connectParticles();
        requestAnimationFrame(animate);
    }

    init();
    animate();
}


// ================= IMAGE PREVIEW =================

const imageInput = document.getElementById("imageInput");

if (imageInput) {
    imageInput.onchange = function (event) {
        let reader = new FileReader();

        reader.onload = function () {
            let preview = document.getElementById("preview");
            preview.src = reader.result;
            preview.style.display = "block";
        }

        reader.readAsDataURL(event.target.files[0]);
    }
}