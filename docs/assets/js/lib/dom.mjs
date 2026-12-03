export const $ = (root, selector) => {
  if (selector === undefined) {
    selector = root;
    root = document;
  }
  return root.querySelector(selector);
};

export const $$ = (root, selector) => {
  if (selector === undefined) {
    selector = root;
    root = document;
  }
  return [...root.querySelectorAll(selector)];
};

export function bindRange(root, name, onChange, format = String) {
  const input = $(root, `[data-control="${name}"]`);
  const output = $(root, `[data-output="${name}"]`);
  if (!input) throw new Error(`missing range control: ${name}`);
  const update = () => {
    const value = Number(input.value);
    if (output) output.value = format(value);
    onChange(value);
  };
  input.addEventListener("input", update);
  update();
  return input;
}

export function bindCheckbox(root, name, onChange) {
  const input = $(root, `[data-control="${name}"]`);
  if (!input) throw new Error(`missing checkbox control: ${name}`);
  const update = () => onChange(input.checked);
  input.addEventListener("change", update);
  update();
  return input;
}

export function bindAction(root, name, onClick) {
  const button = $(root, `[data-action="${name}"]`);
  if (!button) throw new Error(`missing action: ${name}`);
  const handler = (event) => {
    event.preventDefault();
    onClick(button);
  };
  button.addEventListener("click", handler);
  return () => button.removeEventListener("click", handler);
}

export function setText(root, key, value) {
  const target = $(root, `[data-value="${key}"]`);
  if (target) target.textContent = value;
}

export function setReadout(root, text) {
  const target = $(root, "[data-readout]");
  if (target) {
    const escaped = String(text)
      .replaceAll("&", "&amp;")
      .replaceAll("<", "&lt;")
      .replaceAll(">", "&gt;");
    target.innerHTML = escaped.replace(/_([A-Za-z0-9θφ]+)/g, "<sub>$1</sub>");
  }
}
