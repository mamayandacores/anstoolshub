// ===== HAMBURGER MENU =====
const hamburger = document.getElementById('hamburger');
const mobileNav = document.getElementById('mobileNav');
if (hamburger) {
  hamburger.addEventListener('click', () => {
    mobileNav.classList.toggle('open');
  });
}

// ===== TOOL SEARCH FILTER =====
function filterTools() {
  const query = document.getElementById('toolSearch').value.toLowerCase().trim();
  const cards = document.querySelectorAll('.tool-card');
  let visible = 0;
  cards.forEach(card => {
    const name = (card.getAttribute('data-name') || '').toLowerCase();
    const show = name.includes(query);
    card.style.display = show ? 'flex' : 'none';
    if (show) visible++;
  });
  const noResults = document.getElementById('noResults');
  if (noResults) noResults.style.display = visible === 0 ? 'block' : 'none';
}

// ===== CATEGORY FILTER =====
function filterCategory(cat, btn) {
  document.querySelectorAll('.cat-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  const searchInput = document.getElementById('toolSearch');
  if (searchInput) searchInput.value = '';
  const cards = document.querySelectorAll('.tool-card');
  let visible = 0;
  cards.forEach(card => {
    const cardCat = card.getAttribute('data-category') || '';
    const show = cat === 'all' || cardCat === cat;
    card.style.display = show ? 'flex' : 'none';
    if (show) visible++;
  });
  const noResults = document.getElementById('noResults');
  if (noResults) noResults.style.display = visible === 0 ? 'block' : 'none';
}

// ===== COOKIE CONSENT =====
function acceptCookies() {
  localStorage.setItem('cookieAccepted', '1');
  const banner = document.getElementById('cookieBanner');
  if (banner) banner.style.display = 'none';
}
window.addEventListener('load', () => {
  if (localStorage.getItem('cookieAccepted')) {
    const banner = document.getElementById('cookieBanner');
    if (banner) banner.style.display = 'none';
  }
});

// ===== BACK TO TOP =====
const backToTop = document.getElementById('backToTop');
if (backToTop) {
  window.addEventListener('scroll', () => {
    backToTop.classList.toggle('visible', window.scrollY > 300);
  });
}

// ===== HEADER SHADOW ON SCROLL =====
window.addEventListener('scroll', () => {
  const header = document.querySelector('header');
  if (header) {
    header.style.boxShadow = window.scrollY > 10 ? '0 2px 12px rgba(0,0,0,0.08)' : '';
  }
});

// ===== TOAST NOTIFICATION =====
function showToast(msg) {
  const toast = document.getElementById('toast');
  if (!toast) return;
  toast.textContent = msg;
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 2200);
}

// ===== COPY TO CLIPBOARD =====
function copyText(text) {
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(() => showToast('Copied to clipboard!'));
  } else {
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.style.position = 'fixed';
    ta.style.opacity = '0';
    document.body.appendChild(ta);
    ta.select();
    document.execCommand('copy');
    document.body.removeChild(ta);
    showToast('Copied to clipboard!');
  }
}

// ===== RANGE SLIDER VALUE DISPLAY =====
document.querySelectorAll('input[type="range"]').forEach(slider => {
  const display = document.getElementById(slider.id + '_val') || document.getElementById(slider.id + 'Val');
  if (display) {
    display.textContent = slider.value;
    slider.addEventListener('input', () => { display.textContent = slider.value; });
  }
});

// ===== FORM LOADING STATE =====
document.querySelectorAll('form').forEach(form => {
  form.addEventListener('submit', () => {
    const btn = form.querySelector('button[type="submit"]');
    if (btn && !btn.dataset.noLoad) {
      btn.disabled = true;
      const spinner = btn.querySelector('.spinner');
      if (spinner) spinner.style.display = 'inline-block';
    }
  });
});

// ===== TEXT TO SPEECH =====
function speakText() {
  const text = document.getElementById('ttsText');
  if (!text || !text.value.trim()) return showToast('Please enter some text');
  if (!window.speechSynthesis) return showToast('TTS not supported in your browser');
  window.speechSynthesis.cancel();
  const utter = new SpeechSynthesisUtterance(text.value.trim());
  const voiceSelect = document.getElementById('ttsVoice');
  const speedRange = document.getElementById('ttsSpeed');
  if (voiceSelect) {
    const voices = window.speechSynthesis.getVoices();
    utter.voice = voices[voiceSelect.value] || null;
  }
  utter.rate = speedRange ? parseFloat(speedRange.value) : 1;
  window.speechSynthesis.speak(utter);
  showToast('Speaking...');
}

function stopSpeech() {
  if (window.speechSynthesis) {
    window.speechSynthesis.cancel();
    showToast('Stopped');
  }
}

window.speechSynthesis && window.speechSynthesis.onvoiceschanged !== undefined &&
  (window.speechSynthesis.onvoiceschanged = populateTTSVoices);

function populateTTSVoices() {
  const voiceSelect = document.getElementById('ttsVoice');
  if (!voiceSelect) return;
  const voices = window.speechSynthesis.getVoices();
  voiceSelect.innerHTML = '';
  voices.forEach((v, i) => {
    const opt = document.createElement('option');
    opt.value = i;
    opt.textContent = `${v.name} (${v.lang})`;
    voiceSelect.appendChild(opt);
  });
}

// ===== COLOR PICKER =====
function updateColor() {
  const colorInput = document.getElementById('colorInput');
  if (!colorInput) return;
  const hex = colorInput.value;
  const swatch = document.getElementById('colorSwatch');
  if (swatch) swatch.style.background = hex;
  const hexOut = document.getElementById('hexOutput');
  if (hexOut) hexOut.textContent = hex.toUpperCase();
  const r = parseInt(hex.slice(1,3),16);
  const g = parseInt(hex.slice(3,5),16);
  const b = parseInt(hex.slice(5,7),16);
  const rgbOut = document.getElementById('rgbOutput');
  if (rgbOut) rgbOut.textContent = `rgb(${r}, ${g}, ${b})`;
  const max=Math.max(r,g,b)/255, min=Math.min(r,g,b)/255;
  const l=(max+min)/2;
  let s=0, h=0;
  if (max !== min) {
    const d=max-min;
    s=l>0.5?d/(2-max-min):d/(max+min);
    switch(max*255) {
      case r: h=((g-b)/255/d+(g<b?6:0))/6; break;
      case g: h=((b-r)/255/d+2)/6; break;
      default: h=((r-g)/255/d+4)/6;
    }
  }
  const hslOut = document.getElementById('hslOutput');
  if (hslOut) hslOut.textContent = `hsl(${Math.round(h*360)}, ${Math.round(s*100)}%, ${Math.round(l*100)}%)`;
}

// ===== UNIT CONVERTER =====
const unitData = {
  length: {
    units: ['Meter','Kilometer','Centimeter','Millimeter','Mile','Yard','Foot','Inch'],
    toM: [1,1000,0.01,0.001,1609.34,0.9144,0.3048,0.0254]
  },
  weight: {
    units: ['Kilogram','Gram','Milligram','Pound','Ounce','Ton'],
    toM: [1,0.001,0.000001,0.453592,0.0283495,1000]
  },
  temperature: { units: ['Celsius','Fahrenheit','Kelvin'], toM: null },
  volume: {
    units: ['Liter','Milliliter','Gallon (US)','Quart','Pint','Cup','Fluid Ounce'],
    toM: [1,0.001,3.78541,0.946353,0.473176,0.236588,0.0295735]
  },
  speed: {
    units: ['m/s','km/h','mph','knot'],
    toM: [1,0.277778,0.44704,0.514444]
  }
};

function populateUnitSelects() {
  const typeEl = document.getElementById('unitType');
  if (!typeEl) return;
  const type = typeEl.value;
  const data = unitData[type];
  if (!data) return;
  ['fromUnit','toUnit'].forEach((id, i) => {
    const el = document.getElementById(id);
    if (!el) return;
    el.innerHTML = data.units.map((u,j) => `<option value="${j}"${j===i?'selected':''}>${u}</option>`).join('');
  });
  convertUnit();
}

function convertUnit() {
  const typeEl = document.getElementById('unitType');
  if (!typeEl) return;
  const type = typeEl.value;
  const val = parseFloat(document.getElementById('fromValue')?.value) || 0;
  const from = parseInt(document.getElementById('fromUnit')?.value) || 0;
  const to = parseInt(document.getElementById('toUnit')?.value) || 0;
  const data = unitData[type];
  if (!data) return;
  let result;
  if (type === 'temperature') {
    const toCelsius = [v=>v, v=>(v-32)*5/9, v=>v-273.15];
    const fromCelsius = [v=>v, v=>v*9/5+32, v=>v+273.15];
    result = fromCelsius[to](toCelsius[from](val));
  } else {
    result = val * data.toM[from] / data.toM[to];
  }
  const out = document.getElementById('unitResult');
  if (out) out.textContent = `${val} ${data.units[from]} = ${parseFloat(result.toFixed(6))} ${data.units[to]}`;
}

// ===== INVOICE GENERATOR =====
function addInvoiceItem() {
  const tbody = document.getElementById('invoiceItems');
  if (!tbody) return;
  const row = document.createElement('tr');
  row.innerHTML = `<td><input type="text" placeholder="Item description" class="inv-desc"></td><td><input type="number" value="1" min="1" class="inv-qty" oninput="calcInvoice()"></td><td><input type="number" value="0.00" step="0.01" min="0" class="inv-price" oninput="calcInvoice()"></td><td style="text-align:right;font-weight:600" class="inv-total">0.00</td><td><button type="button" onclick="this.closest('tr').remove();calcInvoice()" style="background:none;border:none;color:#EF4444;cursor:pointer;font-size:18px">&times;</button></td>`;
  tbody.appendChild(row);
  calcInvoice();
}

function calcInvoice() {
  let subtotal = 0;
  document.querySelectorAll('#invoiceItems tr').forEach(row => {
    const qty = parseFloat(row.querySelector('.inv-qty')?.value) || 0;
    const price = parseFloat(row.querySelector('.inv-price')?.value) || 0;
    const total = qty * price;
    const td = row.querySelector('.inv-total');
    if (td) td.textContent = total.toFixed(2);
    subtotal += total;
  });
  const taxRate = parseFloat(document.getElementById('invTax')?.value) || 0;
  const tax = subtotal * taxRate / 100;
  const grand = subtotal + tax;
  const st = document.getElementById('invSubtotal');
  const tx = document.getElementById('invTaxAmt');
  const gr = document.getElementById('invGrand');
  if (st) st.textContent = subtotal.toFixed(2);
  if (tx) tx.textContent = tax.toFixed(2);
  if (gr) gr.textContent = grand.toFixed(2);
}

// ===== INIT =====
document.addEventListener('DOMContentLoaded', () => {
  populateTTSVoices();
  populateUnitSelects();
  updateColor();
});
