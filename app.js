const $ = selector => document.querySelector(selector);
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
const skins = [
  ['bob','bob belcher',"bob’s burgers",'dark mustache and plain tee'],
  ['peter','peter griffin','family guy','same family guy set'],
  ['hank','hank hill','king of the hill','t-shirt, jeans and cartoon styling']
];
let shop, audio, pending = false, busy = false, selected;
let sound = true;
try { sound = localStorage.getItem('sound') !== 'off'; } catch {}
const dialog = $('dialog');
function showDetails(key) {
  selected = key;
  if (key === 'about') {
    $('#details').innerHTML = `<h2>skin check</h2>
      <p>checks the fortnite item shop for cleveland brown, including bundles, when you open the app and every five minutes while it’s visible.</p>
      <p>similar skins are cartoon outfits with a matching style. tap one to check its availability.</p>
      <p>shop data and images via <a href="https://fortnite-api.com/" target="_blank" rel="noopener">fortnite-api</a>. this fan app is unaffiliated with epic games.</p>`;
  } else {
    const [,name,series,reason] = skins.find(s => s[0] === key);
    $('#details').innerHTML = `<img class="detail" src="assets/${key}.png" alt=""><h2>${name}</h2><p>${series} · outfit</p><p>${reason}</p><p><strong>${!shop ? 'shop unavailable' : shop.available[key] ? 'in the shop!' : 'not available'}</strong></p>`;
  }
  dialog.setAttribute('aria-label',$('#details h2').textContent);
  if (!dialog.open) dialog.showModal();
}
for (const [key,name,,reason] of skins) {
  const button = document.createElement('button');
  button.className = 'row';
  button.innerHTML = `<img src="assets/${key}.png" alt=""><span>–&nbsp; ${name}<small>${reason}</small></span><svg aria-hidden="true"><use href="#arrow"/></svg>`;
  button.onclick = () => showDetails(key);
  $('#list').append(button);
}
$('#info').onclick = () => showDetails('about');
$('#close').onclick = () => dialog.close();
dialog.onclick = e => { if (e.target === dialog) {
  const box = dialog.getBoundingClientRect();
  if (e.clientX < box.left || e.clientX > box.right || e.clientY < box.top || e.clientY > box.bottom) dialog.close();
}};

function updateSound() {
  $('#sound').setAttribute('aria-pressed',String(sound));
  $('#sound').title = sound ? 'mute sound' : 'enable sound';
}
updateSound();
function chime() {
  if (!sound || !window.AudioContext) return;
  audio ??= new AudioContext();
  if (audio.state !== 'running') {
    pending = true;
    audio.resume().then(() => { if (pending && audio.state === 'running') chime(); }).catch(()=>{});
    return;
  }
  pending = false;
  [523,659,784,1047,1319,1568].forEach((frequency,i) => {
    const note = audio.createOscillator(), gain = audio.createGain();
    const t = audio.currentTime + i * .092;
    note.frequency.value = frequency;
    note.type = 'triangle';
    gain.gain.setValueAtTime(0,t);
    gain.gain.linearRampToValueAtTime(.13,t+.012);
    gain.gain.exponentialRampToValueAtTime(.0001,t+.64);
    note.connect(gain).connect(audio.destination);
    note.start(t); note.stop(t+.65);
  });
}
$('#sound').onclick = () => {
  sound = !sound;
  pending = false;
  try { localStorage.setItem('sound', sound ? 'on' : 'off'); } catch {}
  updateSound();
  if (sound) chime();
  else if (audio) { audio.close(); audio = null; }
};
document.addEventListener('click', e => {
  if (pending && !$('#sound').contains(e.target)) chime();
});
function celebrate() {
  chime();
  if (reduced.matches) return;
  const colors = ['#ff6458','#ffca21','#42bcff','#9963fa','#3bc48a'];
  for (let i=0;i<130;i++) {
    const piece = document.createElement('i');
    piece.style.cssText = `position:fixed;pointer-events:none;z-index:5;top:-20px;left:${Math.random()*100}%;width:10px;height:16px;background:${colors[i%5]}`;
    document.body.append(piece);
    const drift = Math.random()*220-110;
    piece.animate([0,.25,.5,.75,1].map(n => ({
      transform:`translate(${drift*n + Math.sin(n*7)*35}px,${n*110}vh) rotate(${n*740}deg) rotateY(${n*940}deg)`
    })),{duration:2000+Math.random()*1800,delay:Math.random()*1200}).onfinish = () => piece.remove();
  }
}
async function readShop() {
  const bundled = document.documentElement.hasAttribute('data-bundled');
  const controller = new AbortController();
  const timeout = setTimeout(() => controller.abort(), 10000);
  try {
    const response = await fetch(bundled ? 'https://fortnite-api.com/v2/shop' : '/shop', {
      signal: controller.signal, credentials: 'omit', redirect: 'error',
      referrerPolicy: 'no-referrer', cache: 'no-store'
    });
    if (!response.ok) return null;
    const payload = await response.json();
    if (!bundled) return typeof payload.available?.cleveland === 'boolean' ? payload : null;
    const {date, entries} = payload.data;
    const now = new Date();
    if (date.slice(0,10) !== now.toISOString().slice(0,10)) return null;
    const ids = new Set();
    for (const entry of entries) {
      if (entry.inDate && !(Date.parse(entry.inDate) <= now)) continue;
      if (entry.outDate && !(Date.parse(entry.outDate) > now)) continue;
      for (const item of entry.brItems || []) ids.add(item.id.toLowerCase());
    }
    if (!ids.size) return null;
    const outfits = {
      cleveland: 'character_liverromaine', bob: 'character_cyclopsprey',
      peter: 'character_zebrascramble_bacon', hank: 'character_hedgesprig'
    };
    const available = {};
    for (const [key, id] of Object.entries(outfits)) available[key] = ids.has(id);
    return {checked: now.toISOString(), available};
  } finally {
    clearTimeout(timeout);
  }
}

function timestamp() {
  const elapsed = shop && Math.max(0, Math.floor((Date.now()-Date.parse(shop.checked))/60000));
  $('#time').textContent = !shop ? '' : elapsed ? `checked ${elapsed} min ago` : 'checked just now';
}
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
async function check(intro=false) {
  if (busy) return;
  busy = true;
  $('#refresh').disabled = true;
  const before = shop?.available.cleveland;
  const result = readShop().catch(() => null);
  const title = $('h1');
  const animate = intro && !reduced.matches;
  if (intro) {
    await document.fonts.ready;
    const rect = title.getBoundingClientRect();
    const center = `translate(${(innerWidth-rect.width)/2-rect.x}px,${(innerHeight-rect.height)/2-rect.y}px)`;
    title.style.transform = center;
    title.classList.add("ready");
    if (animate) {
      await title.animate([{transform:center+' scale(.65)',opacity:0},{transform:center+' scale(1.05)',offset:.75},{transform:center}],{duration:450,easing:'ease-out'}).finished;
    }
  } else await sleep(450);
  shop = await result;
  const found = shop?.available.cleveland;
  document.body.classList.toggle('found',!!found);
  document.body.classList.toggle('error',!shop);
  $('#status').textContent = !shop ? 'can’t check' : found ? 'in the shop!' : 'not available';
  $('#similar').hidden = !shop || found;
  $('#message').hidden = !!shop && !found;
  $('#message').textContent = !shop ? 'couldn’t verify today’s fortnite shop. try again in a moment.' : 'cleveland brown is available in the fortnite item shop!';
  if (!found) pending = false;
  if (dialog.open) showDetails(selected);
  timestamp();
  if (intro) {
    title.style.transform = '';
    if (animate) {
      const rect = title.getBoundingClientRect();
      const center = `translate(${(innerWidth-rect.width)/2-rect.x}px,${(innerHeight-rect.height)/2-rect.y}px)`;
      await title.animate([{transform:center},{transform:center,offset:.28},{transform:'none'}],{duration:850,easing:'cubic-bezier(.5,0,.2,1)'}).finished;
    }
    document.body.classList.remove('intro');
  }
  $('#refresh').disabled = false;
  busy = false;
  if (found && !before) celebrate();
}
$('#refresh').onclick = () => check();
setInterval(timestamp,15000);
setInterval(() => { if (!document.hidden) check(); },300000);
document.addEventListener('visibilitychange',() => {
  if (!document.hidden && (!shop || Date.now()-Date.parse(shop.checked)>60000)) check();
});
check(true);
