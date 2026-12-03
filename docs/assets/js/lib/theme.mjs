export function readPalette() {
  // Material applies the scheme attribute to <body>; read there so the
  // slate overrides resolve instead of the frozen light values on <html>.
  const styles = getComputedStyle(document.body);
  const get = (name, fallback) =>
    styles.getPropertyValue(name).trim() || fallback;
  return {
    e: get("--lab-e", "#2563eb"),
    b: get("--lab-b", "#b45309"),
    accent: get("--lab-accent", "#0f766e"),
    grid: get("--lab-grid", "rgba(15, 23, 42, 0.12)"),
    panel: get("--lab-panel", "rgba(148, 163, 184, 0.10)"),
    fg: get("--lab-fg", "#1f2328"),
    muted: get("--lab-muted", "#57606a"),
    bg: get("--lab-bg", "#ffffff"),
    danger: get("--lab-danger", "#b91c1c"),
    f: get("--lab-f", "#7c3aed"),
    g: get("--lab-g", "#0891b2"),
  };
}

export function watchTheme(callback) {
  const observer = new MutationObserver(callback);
  observer.observe(document.documentElement, {
    attributes: true,
    attributeFilter: ["data-md-color-scheme"],
  });
  observer.observe(document.body, {
    attributes: true,
    attributeFilter: ["data-md-color-scheme"],
  });
  const media = window.matchMedia("(prefers-color-scheme: dark)");
  media.addEventListener("change", callback);
  return () => {
    observer.disconnect();
    media.removeEventListener("change", callback);
  };
}
