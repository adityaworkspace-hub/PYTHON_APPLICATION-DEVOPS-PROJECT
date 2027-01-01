const io = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && e.target.classList.add('on')), {threshold: .15});
document.querySelectorAll('.reveal').forEach(el => io.observe(el));

document.querySelectorAll('[data-filter]').forEach(b => b.onclick = () => {
  document.querySelectorAll('[data-filter]').forEach(x => x.setAttribute('aria-pressed', x === b));
  document.querySelectorAll('.car').forEach(c => c.hidden = b.dataset.filter !== 'all' && c.dataset.type !== b.dataset.filter);
});

const canvas = document.getElementById('road');
if (canvas) {
  const ctx = canvas.getContext('2d');
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const colors = ['#3ea6ff', '#1c4fc4', '#e4332b', '#eaf2ff'];
  const streaks = Array.from({length: 170}, () => ({a: Math.random() * Math.PI * 2, d: Math.random(), c: colors[Math.random() * 4 | 0]}));
  let speed = 1, target = 1;
  const size = () => { canvas.width = canvas.clientWidth; canvas.height = canvas.clientHeight; };
  addEventListener('resize', size); size();

  const boost = document.getElementById('boost');
  boost.onpointerdown = boost.onkeydown = () => target = 7;
  ['pointerup', 'pointercancel', 'keyup'].forEach(t => addEventListener(t, () => target = 1));

  (function draw() {
    const w = canvas.width, h = canvas.height, x = w / 2, y = h * .4, r = Math.hypot(w, h) * .7;
    speed += (target - speed) * .04;
    ctx.globalCompositeOperation = 'destination-out';
    ctx.fillStyle = 'rgba(0,0,0,.25)';
    ctx.fillRect(0, 0, w, h);
    ctx.globalCompositeOperation = 'source-over';
    for (const s of streaks) {
      const from = s.d * s.d * r;
      s.d += .0025 * speed * (.3 + s.d);
      const to = s.d * s.d * r;
      if (s.d > 1) { s.d = .05; continue; }
      ctx.strokeStyle = s.c;
      ctx.lineWidth = s.d * 3;
      ctx.beginPath();
      ctx.moveTo(x + Math.cos(s.a) * from, y + Math.sin(s.a) * from * .6);
      ctx.lineTo(x + Math.cos(s.a) * (to + speed * s.d * 12), y + Math.sin(s.a) * (to + speed * s.d * 12) * .6);
      ctx.stroke();
    }
    if (!calm) requestAnimationFrame(draw);
  })();
}
