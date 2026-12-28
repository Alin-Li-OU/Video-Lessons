// Stars are kept only in this browser. Nothing is sent anywhere.
const get = () => { try { return JSON.parse(localStorage.getItem('alinli-stars')) || []; } catch { return []; } };
const add = n => { try { localStorage.setItem('alinli-stars', JSON.stringify([...new Set([...get(), n])])); } catch {} };
document.querySelectorAll('.film').forEach(a => a.classList.toggle('done', get().includes(a.dataset.n)));
document.querySelectorAll('.q').forEach(q => q.addEventListener('click', e => {
  const b = e.target.closest('button'); if (!b) return;
  const ok = 'ok' in b.dataset;
  b.className = ok ? 'good' : 'bad';
  q.querySelector('.say').textContent = ok ? q.dataset.yes : q.dataset.no;
  if (ok) add(q.dataset.n);
}));
