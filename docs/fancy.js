// Same rules as fancy_text.py
const STYLES = {
  'Bold': '𝐀𝐚𝟎',
  'Italic': '𝐴𝑎',
  'Bold italic': '𝑨𝒂',
  'Script': '𝓐𝓪',
  'Gothic': '𝕬𝖆',
  'Outline': '𝔸𝕒𝟘',
  'Monospace': '𝙰𝚊𝟶',
};

const MOVED = {
  'Italic': { h: 'ℎ' },
  'Outline': { C: 'ℂ', H: 'ℍ', N: 'ℕ', P: 'ℙ', Q: 'ℚ', R: 'ℝ', Z: 'ℤ' },
};

function fancyLetter(letter, style) {
  if (MOVED[style]?.[letter]) return MOVED[style][letter];
  const starts = [...STYLES[style]];
  for (const [i, [first, last]] of ['AZ', 'az', '09'].entries()) {
    if (starts[i] && letter >= first && letter <= last) {
      return String.fromCodePoint(starts[i].codePointAt() + letter.codePointAt() - first.codePointAt());
    }
  }
  return letter;
}

const fancyText = (text, style) => [...text].map(c => fancyLetter(c, style)).join('');

const plainText = text => text.normalize('NFKC');
