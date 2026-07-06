// Minimal Chart.js-like simple line graph engine (lightweight)

class SimpleChart {
    constructor(ctx, data) {
        this.ctx = ctx;
        this.data = data;
        this.draw();
    }

    update(newData) {
        this.data = newData;
        this.draw();
    }

    draw() {
        const ctx = this.ctx;
        ctx.clearRect(0, 0, 600, 300);

        ctx.beginPath();
        ctx.strokeStyle = "#00ffcc";
        ctx.lineWidth = 2;

        const max = Math.max(...this.data, 10);

        this.data.forEach((val, i) => {
            let x = i * 30;
            let y = 300 - (val / max) * 280;

            if (i === 0) ctx.moveTo(x, y);
            else ctx.lineTo(x, y);
        });

        ctx.stroke();
    }
}