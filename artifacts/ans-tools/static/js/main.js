// Header shadow on scroll
const header = document.getElementById('site-header');
window.addEventListener('scroll', () => {
  header && header.classList.toggle('scrolled', window.scrollY > 10);
  backToTop && backToTop.classList.toggle('show', window.scrollY > 300);
}, { passive: true });

// Hamburger menu
const hamburger = document.getElementById('hamburger');
const navMobile = document.getElementById('nav-mobile');
if (hamburger && navMobile) {
  hamburger.addEventListener('click', () => {
    hamburger.classList.toggle('open');
    navMobile.classList.toggle('open');
  });
}

// Back to top
const backToTop = document.getElementById('back-to-top');
if (backToTop) {
  backToTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
}

// Cookie consent
const cookieBanner = document.getElementById('cookie-banner');
const cookieAccept = document.getElementById('cookie-accept');
if (cookieBanner) {
  if (!localStorage.getItem('cookie_accepted')) {
    setTimeout(() => cookieBanner.classList.add('show'), 800);
  }
  cookieAccept && cookieAccept.addEventListener('click', () => {
    localStorage.setItem('cookie_accepted', '1');
    cookieBanner.classList.remove('show');
  });
}

// Toast notification
function showToast(msg) {
  const toast = document.getElementById('toast');
  if (!toast) return;
  toast.textContent = msg;
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 2200);
}

// Copy to clipboard
function copyText(text, btn) {
  navigator.clipboard.writeText(text).then(() => {
    showToast('Copied to clipboard');
    if (btn) {
      const orig = btn.textContent;
      btn.textContent = 'Copied';
      setTimeout(() => btn.textContent = orig, 1500);
    }
  }).catch(() => {
    const ta = document.createElement('textarea');
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    document.body.removeChild(ta);
    showToast('Copied to clipboard');
  });
}

// Slider value display
document.querySelectorAll('input[type="range"]').forEach(slider => {
  const display = document.getElementById(slider.id + '_val');
  if (display) display.textContent = slider.value;
  slider.addEventListener('input', () => {
    const d = document.getElementById(slider.id + '_val');
    if (d) d.textContent = slider.value;
  });
});

// Tool search filter (homepage)
const searchInput = document.getElementById('tool-search');
const toolCards = document.querySelectorAll('.tool-card');
const noResults = document.getElementById('no-results');
if (searchInput) {
  searchInput.addEventListener('input', filterTools);
}

// Category filter pills
const pills = document.querySelectorAll('.pill');
let activeCategory = 'all';
pills.forEach(pill => {
  pill.addEventListener('click', () => {
    pills.forEach(p => p.classList.remove('active'));
    pill.classList.add('active');
    activeCategory = pill.dataset.cat;
    filterTools();
  });
});

function filterTools() {
  const q = searchInput ? searchInput.value.toLowerCase().trim() : '';
  let visible = 0;
  toolCards.forEach(card => {
    const name = (card.dataset.name || '').toLowerCase();
    const cat = card.dataset.category || '';
    const matchSearch = !q || name.includes(q);
    const matchCat = activeCategory === 'all' || cat === activeCategory;
    const show = matchSearch && matchCat;
    card.classList.toggle('hidden', !show);
    if (show) visible++;
  });
  if (noResults) noResults.style.display = visible === 0 ? 'block' : 'none';
}

// Form loading state
document.querySelectorAll('form').forEach(form => {
  form.addEventListener('submit', () => {
    const btn = form.querySelector('button[type="submit"]');
    if (btn && !btn.disabled) {
      btn.disabled = true;
      const spinner = btn.querySelector('.spinner');
      if (spinner) spinner.style.display = 'inline-block';
      const txt = btn.querySelector('.btn-text');
      if (txt) txt.textContent = 'Processing...';
    }
  });
});

// Invoice: add/remove items
const addItemBtn = document.getElementById('add-item');
const itemsContainer = document.getElementById('invoice-items');
if (addItemBtn && itemsContainer) {
  addItemBtn.addEventListener('click', () => {
    const row = document.createElement('div');
    row.className = 'invoice-item-row';
    row.innerHTML = `
      <input type="text" name="item_desc" placeholder="Item description" required>
      <input type="number" name="item_qty" placeholder="Qty" value="1" min="0.01" step="0.01" required>
      <input type="number" name="item_price" placeholder="Price" value="0.00" min="0" step="0.01" required>
      <button type="button" class="remove-item-btn" onclick="this.closest('.invoice-item-row').remove()">&times;</button>`;
    itemsContainer.appendChild(row);
  });
}

// Color picker live preview
const colorInput = document.getElementById('hex-input');
const colorSwatch = document.getElementById('color-swatch');
if (colorInput && colorSwatch) {
  colorInput.addEventListener('input', e => {
    const val = e.target.value;
    if (/^#?[0-9A-Fa-f]{6}$/.test(val)) {
      colorSwatch.style.background = val.startsWith('#') ? val : '#' + val;
    }
  });
}

// TTS (Text to Speech)
const ttsBtn = document.getElementById('tts-speak');
const ttsStop = document.getElementById('tts-stop');
const ttsText = document.getElementById('tts-text');
const ttsRate = document.getElementById('tts-rate');
const ttsPitch = document.getElementById('tts-pitch');
const ttsVoice = document.getElementById('tts-voice');

if (ttsBtn && ttsText) {
  // Populate voice list
  function populateVoices() {
    if (!ttsVoice) return;
    const voices = speechSynthesis.getVoices();
    ttsVoice.innerHTML = '';
    voices.forEach((v, i) => {
      const opt = document.createElement('option');
      opt.value = i;
      opt.textContent = `${v.name} (${v.lang})`;
      ttsVoice.appendChild(opt);
    });
  }
  populateVoices();
  if (speechSynthesis.onvoiceschanged !== undefined) {
    speechSynthesis.onvoiceschanged = populateVoices;
  }

  ttsBtn.addEventListener('click', () => {
    if (!ttsText.value.trim()) return;
    speechSynthesis.cancel();
    const utt = new SpeechSynthesisUtterance(ttsText.value);
    if (ttsRate) utt.rate = parseFloat(ttsRate.value) || 1;
    if (ttsPitch) utt.pitch = parseFloat(ttsPitch.value) || 1;
    if (ttsVoice) {
      const voices = speechSynthesis.getVoices();
      utt.voice = voices[parseInt(ttsVoice.value)] || null;
    }
    speechSynthesis.speak(utt);
  });

  ttsStop && ttsStop.addEventListener('click', () => speechSynthesis.cancel());
}

// QR live size preview
const qrSize = document.getElementById('qr-size');
if (qrSize) {
  qrSize.addEventListener('input', () => {
    const d = document.getElementById('qr-size_val');
    if (d) d.textContent = qrSize.value;
  });
}

// Unit converter - populate unit dropdowns based on category
const unitCat = document.getElementById('unit-category');
const unitFrom = document.getElementById('unit-from');
const unitTo = document.getElementById('unit-to');
const unitSets = {
  length: ['mm', 'cm', 'm', 'km', 'inch', 'foot', 'yard', 'mile'],
  weight: ['mg', 'g', 'kg', 'ton', 'oz', 'lb'],
  temperature: ['celsius', 'fahrenheit', 'kelvin'],
  volume: ['ml', 'l', 'gallon', 'quart', 'pint', 'cup', 'fl_oz'],
  speed: ['kmh', 'mph', 'ms', 'knot']
};
if (unitCat && unitFrom && unitTo) {
  function updateUnits() {
    const cat = unitCat.value;
    const units = unitSets[cat] || [];
    unitFrom.innerHTML = units.map(u => `<option value="${u}">${u}</option>`).join('');
    unitTo.innerHTML = units.map((u, i) => `<option value="${u}" ${i === 1 ? 'selected' : ''}>${u}</option>`).join('');
  }
  unitCat.addEventListener('change', updateUnits);
  updateUnits();
}
