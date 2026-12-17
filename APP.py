<!DOCTYPE html>
<html lang="zh-TW">
<head>
  <meta charset="UTF-8">
  <title>三跑道跑酷小遊戲</title>
  <style>
    body { margin: 0; display: flex; flex-direction: column; justify-content: center; align-items: center; height: 100vh; background: #0d1117; color: #fff; font-family: Arial, sans-serif; }
    canvas { border: 2px solid #30363d; border-radius: 10px; background: #161b22; }
  </style>
</head>
<body>
  <h3>🏃‍♂️ 三跑道跑酷（← → 移動｜↑ / 空白鍵 跳躍｜R 重來）</h3>
  <canvas id="c" width="420" height="600"></canvas>
  <script>
    const c = document.getElementById("c"), ctx = c.getContext("2d");
    const LANES =;
    let lane = 1, p = { x: 188, y: 480, w: 44, h: 44, jump: false, jt: 0 };
    let obs = [], coins = [], score = 0, coinCount = 0, timer = 0, over = false;

    window.addEventListener("keydown", e => {
      if (["ArrowUp","ArrowLeft","ArrowRight","Space"].includes(e.code)) e.preventDefault();
      if (!over) {
        if ((e.key === "ArrowLeft" || e.key === "a") && lane > 0) lane--;
        if ((e.key === "ArrowRight" || e.key === "d") && lane < 2) lane++;
        if ((e.key === "ArrowUp" || e.key === "w" || e.code === "Space") && !p.jump) { p.jump = true; p.jt = 35; }
      } else if (e.key === "r" || e.key === "R") {
        lane = 1; p.x = 188; p.jump = false; obs = []; coins = []; score = 0; coinCount = 0; over = false;
      }
    });

    function hit(a, b) {
      return a.x < b.x + b.w && a.x + a.w > b.x && a.y < b.y + b.h && a.y + a.h > b.y;
    }

    function loop() {
      if (!over) {
        p.x += (LANES[lane] - p.w / 2 - p.x) * 0.25;
        if (p.jump && --p.jt <= 0) p.jump = false;
        score++;
        let spd = 5 + Math.floor(score / 500);
        if (++timer >= 45) {
          timer = 0;
          let r = Math.floor(Math.random() * 3);
          if (Math.random() < 0.7) obs.push({ x: LANES[r] - 28, y: -40, w: 56, h: 36, s: spd });
          else coins.push({ x: LANES[r] - 12, y: -40, w: 24, h: 24, s: spd });
        }
        obs = obs.filter(o => {
          o.y += o.s;
          if (hit(p, o) && !p.jump) over = true;
          return o.y <= c.height;
        });
        coins = coins.filter(cn => {
          cn.y += cn.s;
          if (hit(p, cn)) { coinCount++; score += 50; return false; }
          return cn.y <= c.height;
        });
      }

      ctx.clearRect(0, 0, c.width, c.height);
      ctx.strokeStyle = "#30363d";
      LANES.forEach(x => { ctx.beginPath(); ctx.moveTo(x, 0); ctx.lineTo(x, c.height); ctx.stroke(); });

      ctx.fillStyle = "#FFD700";
      coins.forEach(cn => { ctx.beginPath(); ctx.arc(cn.x + 12, cn.y + 12, 12, 0, Math.PI * 2); ctx.fill(); });

      ctx.fillStyle = "#f85149";
      obs.forEach(o => ctx.fillRect(o.x, o.y, o.w, o.h));

      let off = p.jump ? 10 : 0;
      ctx.fillStyle = p.jump ? "#3fb950" : "#58a6ff";
      ctx.fillRect(p.x - off / 2, p.y - off / 2, p.w + off, p.h + off);

      ctx.fillStyle = "#fff"; ctx.font = "bold 20px Arial";
      ctx.fillText("Score: " + score, 15, 30);
      ctx.fillStyle = "#FFD700";
      ctx.fillText("Coins: " + coinCount, 15, 58);

      if (over) {
        ctx.fillStyle = "rgba(0,0,0,0.75)"; ctx.fillRect(0, 0, c.width, c.height);
        ctx.fillStyle = "#f85149"; ctx.font = "bold 36px Arial"; ctx.textAlign = "center";
        ctx.fillText("GAME OVER", c.width / 2, c.height / 2 - 15);
        ctx.fillStyle = "#fff"; ctx.font = "18px Arial";
        ctx.fillText("按 R 重新開始", c.width / 2, c.height / 2 + 20);
        ctx.textAlign = "left";
      }
      requestAnimationFrame(loop);
    }
    loop();
  </script>
</body>
</html>
