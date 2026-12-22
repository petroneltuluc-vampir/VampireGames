// Light or dark: your choice from the main page's button, or the phone's setting until you choose.
// Loaded in <head> before the styles, so a page never flashes in the wrong colours.
(() => {
  const root = document.documentElement, phone = matchMedia('(prefers-color-scheme: dark)');
  const saved = () => { try { return localStorage.getItem('vg-theme'); } catch { return null; } };
  let picked = null; // keeps the choice on this page even if storage is blocked
  function apply() {
    const t = saved() || picked, dark = t ? t === 'dark' : phone.matches;
    root.dataset.theme = dark ? 'dark' : 'light';
    const m = document.querySelector('meta[name="theme-color"]');
    if (m) m.content = dark ? '#131314' : '#f0f1f3';
    try { window.VGApp.setDark(dark); } catch {} // the Android app's status and navigation bars
    window.dispatchEvent(new Event('vg-theme'));
  }
  window.VGTheme = {
    dark: () => root.dataset.theme === 'dark',
    toggle() { picked = this.dark() ? 'light' : 'dark'; try { localStorage.setItem('vg-theme', picked); } catch {} apply(); }
  };
  phone.addEventListener('change', apply);
  window.addEventListener('storage', apply);
  window.addEventListener('pageshow', e => { if (e.persisted) apply(); });
  apply();
})();
