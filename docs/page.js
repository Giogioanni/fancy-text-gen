const input = document.getElementById('text');
const list = document.getElementById('styles');

const rows = [...Object.keys(STYLES), 'Back to plain'].map(style => {
  const row = document.createElement('button');
  row.innerHTML = '<span class="name"></span><span class="fancy"></span><span class="copy">Copy</span>';
  const [name, fancy, copy] = row.children;
  name.textContent = style;

  row.onclick = async () => {
    try {
      await navigator.clipboard.writeText(fancy.textContent);
      copy.textContent = 'Copied';
    } catch {
      copy.textContent = "Couldn't copy";
    }
    clearTimeout(row.timer);
    row.timer = setTimeout(() => { copy.textContent = 'Copy'; }, 1500);
  };

  list.append(row);
  return { style, row, fancy };
});

function update() {
  const text = plainText(input.value || input.placeholder);
  list.style.setProperty('--size', Math.max(0.5, Math.min(1, 24 / text.length)));
  for (const { style, row, fancy } of rows) {
    fancy.textContent = STYLES[style] ? fancyText(text, style) : text;
    row.setAttribute('aria-label', `${style}: copy ${text}`);
  }
}

input.oninput = update;
update();
