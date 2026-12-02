import { circle, clear, createCanvasView, label, line } from "../lib/canvas.mjs";
import { $, bindAction, bindCheckbox, bindRange, setReadout, setText } from "../lib/dom.mjs";
import { formatExp, formatFixed, formatPercent } from "../lib/math.mjs";
import {
  RESOLUTION_LADDER,
  binaryChannel,
  cumulativeBayesFactor,
  posteriorProbability,
} from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

const TERMS = ["tesla", "thought", "remote_viewing", "psi", "cybernetics"];
const TERM_LABELS = {
  tesla: "Tesla",
  thought: "thought",
  remote_viewing: "remote viewing",
  psi: "psi",
  cybernetics: "cybernetics",
};
const METRICS = [
  ["documents", "documents"],
  ["pages", "pages"],
  ["contexts", "contexts"],
];

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    prior: 0.5,
    coupling: 0.5,
    includeNull: true,
  };
  let palette = readPalette();

  const totals = () => {
    const bf = cumulativeBayesFactor({ includeNull: state.includeNull });
    return {
      bf,
      documentary: cumulativeBayesFactor({ includeNull: false }),
      posterior: posteriorProbability({
        priorProbability: state.prior,
        bayesFactor: bf,
      }),
      channel: binaryChannel({ coupling: state.coupling }),
    };
  };

  const view = createCanvasView(canvas, draw);

  function drawLadder(ctx, rect, font) {
    label(ctx, "Resolution ladder: scalar + term", rect.x, rect.y - 12, {
      color: palette.fg,
      font,
    });
    const max = 7;
    const rowHeight = rect.height / TERMS.length;
    const barHeight = 7;
    const labelWidth = 96;
    TERMS.forEach((term, index) => {
      const center = rect.y + index * rowHeight + rowHeight / 2;
      label(ctx, TERM_LABELS[term], rect.x, center, {
        color: term === "thought" ? palette.danger : palette.fg,
        font: "10px system-ui, sans-serif",
      });
      METRICS.forEach(([key], offset) => {
        const value = RESOLUTION_LADDER[term][key];
        const width = (value / max) * (rect.width - labelWidth);
        const y = center - barHeight * 1.7 + offset * barHeight * 1.7;
        ctx.save();
        ctx.fillStyle =
          offset === 0 ? palette.e : offset === 1 ? palette.accent : palette.b;
        ctx.fillRect(rect.x + labelWidth, y, Math.max(value ? 2 : 0, width), barHeight);
        ctx.restore();
        label(ctx, String(value), rect.x + labelWidth + width + 5, y + barHeight / 2, {
          color: palette.muted,
          font: "9px system-ui, sans-serif",
        });
      });
    });
    label(ctx, "thought: 0 pages / 0 contexts", rect.x, rect.y + rect.height + 12, {
      color: palette.danger,
      font: "9px system-ui, sans-serif",
    });
    [
      ["documents", palette.e],
      ["pages", palette.accent],
      ["contexts", palette.b],
    ].forEach(([name, color], index) => {
      const x = rect.x + index * 84;
      ctx.save();
      ctx.fillStyle = color;
      ctx.fillRect(x, rect.y + rect.height + 30, 8, 8);
      ctx.restore();
      label(ctx, name, x + 11, rect.y + rect.height + 34, {
        color: palette.muted,
        font: "8px system-ui, sans-serif",
      });
    });
  }

  function drawChannel(ctx, rect, font) {
    label(ctx, "Finite channel", rect.x, rect.y - 12, {
      color: palette.fg,
      font,
    });
    const mid = rect.y + rect.height / 2;
    line(ctx, [[rect.x, mid], [rect.x + rect.width, mid]], {
      color: palette.grid,
      width: 1,
      dash: [4, 4],
    });
    const steps = 60;
    const miPoints = [];
    const accPoints = [];
    for (let index = 0; index <= steps; index += 1) {
      const coupling = index / steps;
      const channel = binaryChannel({ coupling });
      const x = rect.x + coupling * rect.width;
      accPoints.push([x, rect.y + rect.height - channel.decoderAccuracy * rect.height]);
      miPoints.push([x, rect.y + rect.height - channel.mutualInformation * rect.height]);
    }
    line(ctx, accPoints, { color: palette.accent, width: 2 });
    line(ctx, miPoints, { color: palette.e, width: 2 });
    const current = binaryChannel({ coupling: state.coupling });
    const markerX = rect.x + state.coupling * rect.width;
    circle(ctx, markerX, rect.y + rect.height - current.decoderAccuracy * rect.height, 4, {
      fill: palette.accent,
    });
    circle(ctx, markerX, rect.y + rect.height - current.mutualInformation * rect.height, 4, {
      fill: palette.e,
    });
    label(ctx, "accuracy", rect.x + 4, rect.y + 10, {
      color: palette.accent,
      font: "9px system-ui, sans-serif",
    });
    label(ctx, "mutual information", rect.x + 4, rect.y + 24, {
      color: palette.e,
      font: "9px system-ui, sans-serif",
    });
    label(ctx, "g = 0", rect.x, rect.y + rect.height + 12, {
      color: palette.muted,
      font: "9px system-ui, sans-serif",
    });
    label(ctx, "g = 1", rect.x + rect.width, rect.y + rect.height + 12, {
      color: palette.muted,
      font: "9px system-ui, sans-serif",
      align: "right",
    });
  }

  function drawPosterior(ctx, rect, font) {
    const current = totals();
    label(ctx, "Posterior: scalar-thought channel", rect.x, rect.y - 12, {
      color: palette.fg,
      font,
    });
    ctx.save();
    ctx.fillStyle = palette.panel;
    ctx.fillRect(rect.x, rect.y, rect.width, 22);
    ctx.fillStyle = palette.danger;
    ctx.fillRect(rect.x, rect.y, Math.max(1, current.posterior * rect.width), 22);
    ctx.restore();
    label(ctx, formatPercent(current.posterior, 3), rect.x + 4, rect.y + 11, {
      color: palette.fg,
      font: "10px system-ui, sans-serif",
    });
    label(
      ctx,
      `documentary BF ${formatFixed(current.documentary, 4)} · total BF ${formatExp(current.bf, 2)}`,
      rect.x,
      rect.y + 42,
      { color: palette.muted, font: "10px system-ui, sans-serif" },
    );
    label(
      ctx,
      "Stargate: best organizing hypothesis, not a validated channel",
      rect.x,
      rect.y + 62,
      { color: palette.fg, font: "10px system-ui, sans-serif" },
    );
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const font = "12px system-ui, sans-serif";
    const left = { x: 20, y: 54, width: width * 0.46, height: height - 120 };
    const rightX = width * 0.52;
    const rightWidth = width - rightX - 20;
    drawLadder(ctx, left, font);
    drawChannel(ctx, { x: rightX, y: 54, width: rightWidth, height: 180 }, font);
    drawPosterior(
      ctx,
      { x: rightX, y: 300, width: rightWidth, height: 22 },
      font,
    );
  }

  function readoutValues() {
    const current = totals();
    const thought = RESOLUTION_LADDER.thought;
    setText(root, "documentary-bf", formatFixed(current.documentary, 4));
    setText(root, "total-bf", formatExp(current.bf, 3));
    setText(root, "posterior", formatPercent(current.posterior, 3));
    setText(root, "mutual-information", formatFixed(current.channel.mutualInformation, 3));
    setText(root, "decoder-accuracy", formatFixed(current.channel.decoderAccuracy, 3));
    setText(
      root,
      "thought-rung",
      `${thought.documents} documents / ${thought.pages} pages / ${thought.contexts} contexts`,
    );
    setText(root, "best-organizing", "Stargate");
    setReadout(
      root,
      `Posterior ${formatPercent(current.posterior, 3)} · total BF ${formatExp(current.bf, 2)} · ` +
        `I ${formatFixed(current.channel.mutualInformation, 2)} bits · accuracy ` +
        `${formatFixed(current.channel.decoderAccuracy, 2)} · Stargate is the best organizing ` +
        `hypothesis, not a validated channel.`,
    );
  }

  const priorInput = bindRange(
    root,
    "prior",
    (value) => {
      state.prior = value;
      view.invalidate();
      readoutValues();
    },
    (value) => formatPercent(value, 0),
  );
  const couplingInput = bindRange(
    root,
    "coupling",
    (value) => {
      state.coupling = value;
      view.invalidate();
      readoutValues();
    },
    (value) => formatFixed(value, 2),
  );
  const nullInput = bindCheckbox(root, "null-evidence", (checked) => {
    state.includeNull = checked;
    view.invalidate();
    readoutValues();
  });

  bindAction(root, "reset", () => {
    state.prior = 0.5;
    state.coupling = 0.5;
    state.includeNull = true;
    priorInput.value = "0.5";
    couplingInput.value = "0.5";
    nullInput.checked = true;
    priorInput.dispatchEvent(new Event("input"));
    couplingInput.dispatchEvent(new Event("input"));
    view.invalidate();
    readoutValues();
  });

  const stopTheme = watchTheme(() => {
    palette = readPalette();
    view.invalidate();
  });

  readoutValues();

  return {
    destroy() {
      stopTheme();
      view.dispose();
    },
  };
}
