import {
  arrow,
  circle,
  clear,
  createCanvasView,
  label,
  line,
} from "../lib/canvas.mjs";
import { createAnimator, watchVisibility } from "../lib/anim.mjs";
import {
  $,
  bindAction,
  bindCheckbox,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { formatExp, lerp } from "../lib/math.mjs";
import { convergenceModes, wavenumber } from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

const TRADITIONS = [
  {
    id: "whittaker",
    title: "Whittaker",
    detail: "representation",
    note: "two scalars, two modes",
  },
  {
    id: "tesla",
    title: "Tesla",
    detail: "engineering",
    note: "near field / cavity",
  },
  {
    id: "stargate",
    title: "Stargate",
    detail: "documents",
    note: "candidate mechanism",
  },
  {
    id: "kozyrev",
    title: "Kozyrev",
    detail: "model",
    note: "pseudo-scalar; no field equation",
  },
];

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    whittaker: true,
    tesla: true,
    stargate: true,
    kozyrev: true,
    massless: true,
    massLog: -18,
    time: 0,
  };
  let palette = readPalette();

  const massEV = () => (state.massless ? 0 : 10 ** state.massLog);
  const modes = () =>
    convergenceModes({ massEV: massEV(), k: wavenumber(1e8) });
  const selected = () =>
    TRADITIONS.filter((tradition) => state[tradition.id]).length;

  const view = createCanvasView(canvas, draw);
  const animator = createAnimator({
    onTick(dt) {
      state.time += dt;
      view.invalidate();
    },
  });

  function drawWarrants(ctx, rect, font) {
    label(ctx, "warrants", rect.x, rect.y - 12, {
      color: palette.fg,
      font,
    });
    const gap = 10;
    const cardW = (rect.width - gap) / 2;
    const cardH = Math.min(66, rect.height * 0.16);
    const cards = TRADITIONS.map((tradition, index) => ({
      ...tradition,
      x: rect.x + (index % 2) * (cardW + gap),
      y: rect.y + Math.floor(index / 2) * (cardH + gap),
      width: cardW,
      height: cardH,
    }));

    const center = {
      x: rect.x + rect.width / 2,
      y: rect.y + rect.height - 82,
    };

    cards.forEach((card, index) => {
      const active = Boolean(state[card.id]);
      const color = active ? palette.accent : palette.muted;
      ctx.save();
      ctx.fillStyle = active ? palette.panel : "transparent";
      ctx.strokeStyle = color;
      ctx.lineWidth = active ? 2 : 1;
      ctx.setLineDash(card.id === "kozyrev" && active ? [5, 4] : []);
      ctx.fillRect(card.x, card.y, card.width, card.height);
      ctx.strokeRect(card.x, card.y, card.width, card.height);
      ctx.restore();

      label(ctx, card.title, card.x + 10, card.y + 18, {
        color: active ? palette.fg : palette.muted,
        font,
      });
      label(ctx, card.detail, card.x + 10, card.y + 36, {
        color,
        font: "10px system-ui, sans-serif",
      });
      label(ctx, card.note, card.x + 10, card.y + 52, {
        color: palette.muted,
        font: "9px system-ui, sans-serif",
      });

      if (!active) return;
      const startX = card.x + card.width / 2;
      const startY = card.y + card.height;
      line(ctx, [[startX, startY], [center.x, center.y - 30]], {
        color,
        width: 1.5,
        dash: card.id === "kozyrev" ? [5, 4] : [],
      });
      const phase = (state.time * 0.35 + index * 0.17) % 1;
      circle(ctx, lerp(startX, center.x, phase), lerp(startY, center.y - 30, phase), 3, {
        fill: color,
        stroke: palette.bg,
        width: 1,
      });
    });

    ctx.save();
    ctx.fillStyle = palette.panel;
    ctx.strokeStyle = palette.b;
    ctx.lineWidth = 2;
    ctx.fillRect(center.x - 92, center.y - 30, 184, 58);
    ctx.strokeRect(center.x - 92, center.y - 30, 184, 58);
    ctx.restore();
    label(ctx, "claimed scalar channel", center.x, center.y - 8, {
      color: palette.fg,
      font,
      align: "center",
    });
    label(ctx, "one object, zero measurements", center.x, center.y + 12, {
      color: palette.muted,
      font: "10px system-ui, sans-serif",
      align: "center",
    });
    label(
      ctx,
      `${selected()} warrants selected; modes added: 0`,
      center.x,
      center.y + 46,
      {
        color: palette.muted,
        font: "10px system-ui, sans-serif",
        align: "center",
      },
    );
  }

  function drawModes(ctx, rect, font) {
    label(ctx, "mode space", rect.x, rect.y - 12, {
      color: palette.fg,
      font,
    });
    const ox = rect.x + rect.width * 0.52;
    const oy = rect.y + rect.height * 0.68;
    const kTop = oy - Math.min(120, rect.height * 0.38);

    line(ctx, [[ox, oy], [ox, kTop]], {
      color: palette.muted,
      width: 1.5,
      dash: [4, 4],
    });
    arrow(ctx, ox, oy, ox, kTop, { color: palette.muted, width: 1.5, head: 7 });
    label(ctx, "k", ox + 10, kTop + 10, { color: palette.muted, font });

    const span = Math.min(110, rect.width * 0.3);
    arrow(ctx, ox, oy, ox - span, oy - span * 0.72, {
      color: palette.f,
      width: 2,
      head: 8,
    });
    arrow(ctx, ox, oy, ox + span, oy - span * 0.72, {
      color: palette.g,
      width: 2,
      head: 8,
    });
    label(ctx, "F", ox - span + 4, oy - span * 0.72 - 10, {
      color: palette.f,
      font,
    });
    label(ctx, "G", ox + span - 12, oy - span * 0.72 - 10, {
      color: palette.g,
      font,
    });

    const current = modes();
    if (current.longitudinal) {
      arrow(ctx, ox, oy, ox, oy - 70, {
        color: palette.b,
        width: 3,
        head: 9,
      });
      label(ctx, "third mode (mass only)", ox + 10, oy - 78, {
        color: palette.b,
        font: "10px system-ui, sans-serif",
      });
      label(ctx, `weight ${formatExp(current.fraction, 1)}`, ox + 10, oy - 62, {
        color: palette.muted,
        font: "9px system-ui, sans-serif",
      });
    } else {
      label(ctx, "third mode: absent", ox + 10, oy - 76, {
        color: palette.muted,
        font: "10px system-ui, sans-serif",
      });
    }

    circle(ctx, rect.x + 34, rect.y + 34, 18, {
      fill: "transparent",
      stroke: palette.danger,
      width: 1.5,
      dash: [4, 4],
    });
    label(ctx, "time", rect.x + 34, rect.y + 32, {
      color: palette.danger,
      font: "9px system-ui, sans-serif",
      align: "center",
    });
    label(ctx, "no field equation", rect.x + 58, rect.y + 30, {
      color: palette.danger,
      font: "9px system-ui, sans-serif",
    });
    label(ctx, "outside the EM mode space", rect.x + 58, rect.y + 44, {
      color: palette.muted,
      font: "9px system-ui, sans-serif",
    });

    label(
      ctx,
      current.longitudinal
        ? `${current.total} modes: 2 transverse + 1 longitudinal`
        : "2 transverse modes; no third mode",
      rect.x,
      rect.y + rect.height - 4,
      { color: palette.fg, font: "11px system-ui, sans-serif" },
    );
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const font =
      width < 700 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";
    const margin = 24;
    const gap = 16;
    const left = {
      x: margin,
      y: 58,
      width: width * 0.46,
      height: height - 92,
    };
    const right = {
      x: left.x + left.width + gap,
      y: 58,
      width: width - left.width - gap - margin * 2,
      height: height - 92,
    };
    drawWarrants(ctx, left, font);
    drawModes(ctx, right, font);
  }

  function readoutValues() {
    const current = modes();
    const mass = massEV();
    const boundState =
      mass === 0
        ? "massless"
        : mass <= 1e-18
          ? "at or below the bound; unobservable"
          : "above the photon-mass bound";
    setText(root, "selected", String(selected()));
    setText(root, "modes-transverse", "2");
    setText(root, "modes-longitudinal", current.longitudinal ? "1" : "0");
    setText(root, "modes-total", String(current.total));
    setText(root, "proca-fraction", formatExp(current.fraction, 2));
    setText(
      root,
      "kozyrev-status",
      state.kozyrev ? "pseudo-scalar; no field equation" : "not selected",
    );
    setReadout(
      root,
      `Independent modes: ${current.total} · ${selected()} warrants selected · ` +
        `modes added by warrants: 0 · mass: ${boundState}`,
    );
  }

  const massInput = bindRange(
    root,
    "mass-log",
    (value) => {
      state.massLog = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${formatExp(10 ** value, 1)} eV/c²`,
  );

  const masslessInput = bindCheckbox(root, "massless", (checked) => {
    state.massless = checked;
    massInput.disabled = checked;
    view.invalidate();
    readoutValues();
  });
  massInput.disabled = state.massless;

  TRADITIONS.forEach((tradition) => {
    bindCheckbox(root, tradition.id, (checked) => {
      state[tradition.id] = checked;
      view.invalidate();
      readoutValues();
    });
  });

  const playButton = $('[data-action="play"]');
  playButton.textContent = animator.playing ? "Pause" : "Play";
  bindAction(root, "play", (button) => {
    const playing = animator.toggle();
    button.textContent = playing ? "Pause" : "Play";
    view.invalidate();
  });
  bindAction(root, "step", () => {
    animator.pause();
    playButton.textContent = "Play";
    animator.step(0.1);
    readoutValues();
  });
  bindAction(root, "reset", () => {
    TRADITIONS.forEach((tradition) => {
      state[tradition.id] = true;
      const input = $(root, `[data-control="${tradition.id}"]`);
      if (input) input.checked = true;
    });
    state.massless = true;
    state.massLog = -18;
    state.time = 0;
    masslessInput.checked = true;
    massInput.value = String(state.massLog);
    massInput.disabled = true;
    const massOutput = $('[data-output="mass-log"]');
    if (massOutput) massOutput.value = `${formatExp(1e-18, 1)} eV/c²`;
    view.invalidate();
    readoutValues();
  });

  const stopTheme = watchTheme(() => {
    palette = readPalette();
    view.invalidate();
  });
  const stopVisibility = watchVisibility(canvas, (visible) => {
    if (!visible) {
      animator.pause();
      playButton.textContent = "Play";
    }
  });

  readoutValues();

  return {
    destroy() {
      stopTheme();
      stopVisibility();
      animator.dispose();
      view.dispose();
    },
  };
}
