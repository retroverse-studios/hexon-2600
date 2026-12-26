// The cartridge, in the page. The button under a finger or a mouse presses the emulator's Space.
const $ = (id) => document.getElementById(id);
const screen = $('screen'), power = $('power'), fire = $('fire'), sound = $('sound'), note = $('status');
const player = window.TwoVoicesPlayer && window.TwoVoicesPlayer.mount({ canvas: $('tv'), rom: 'hexon.bin', worker: 'player/worker.js', keys: screen });
if (!player) { power.disabled = true; note.textContent = 'The player did not load. Reload the page to try again.'; }
let on = true;
power.onclick = async () => {
  power.disabled = true;
  note.textContent = 'Loading';
  try {
    await player.start();
    player.sound(on);
    $('cover').hidden = true;
    fire.disabled = false;
    screen.focus({ preventScroll: true });
  } catch (e) {
    power.disabled = false;
    note.textContent = `The emulator could not start: ${e.message}`;
  }
};
let down = false;
function press(yes) {
  if (yes === down) return;
  down = yes;
  fire.classList.toggle('down', yes);
  const e = new KeyboardEvent(yes ? 'keydown' : 'keyup', { key: ' ', bubbles: true, cancelable: true });
  Object.defineProperty(e, 'keyCode', { get: () => 32 });       // the emulator reads keyCode
  screen.dispatchEvent(e);
}
fire.addEventListener('pointerdown', (e) => { e.preventDefault(); fire.setPointerCapture(e.pointerId); press(true); });
for (const t of ['pointerup', 'pointercancel', 'lostpointercapture', 'blur']) fire.addEventListener(t, () => press(false));
for (const [t, yes] of [['keydown', true], ['keyup', false]]) fire.addEventListener(t, (e) => { if (e.key === ' ' || e.key === 'Enter') { e.preventDefault(); press(yes); } });
fire.addEventListener('contextmenu', (e) => e.preventDefault());
screen.addEventListener('keydown', (e) => { if (e.target === screen && [' ', 'ArrowUp', 'ArrowDown'].includes(e.key)) e.preventDefault(); });
sound.onclick = () => { on = !on; sound.textContent = on ? 'Sound on' : 'Sound off'; if (player) player.sound(on); };
addEventListener('resize', () => player && player.resize());
