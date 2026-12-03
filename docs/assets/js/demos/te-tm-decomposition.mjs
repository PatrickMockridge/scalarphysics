import {
  arrow,
  clear,
  createCanvasView,
  label,
  line,
  polygon,
  richLabel,
} from "../lib/canvas.mjs";
import {
  $,
  bindAction,
  bindCheckbox,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { degToRad, formatExp, formatFixed, formatPercent } from "../lib/math.mjs";
import {
  sectorFractions,
  teTmBasis,
  transverseBasis,
} from "../lib/physics.mjs";
import { add, dot, normalize, project, scale } from "../lib/vec3.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    psiDeg: 37,
    thetaDeg: 35,
    yawDeg: 35,
    pitchDeg: 20,
    showPlane: true,
    showProjections: true,
    showLabels: true,
  };
  let palette = readPalette();
  const view = createCanvasView(canvas, draw);

  function geometry() {
    const theta = degToRad(state.thetaDeg);
    const psi = degToRad(state.psiDeg);
    const kVec = [Math.sin(theta), 0, Math.cos(theta)];
    const [e1, e2] = transverseBasis(kVec);
    const [eF, eG] = teTmBasis(kVec, 1);
    const field = add(scale(e1, Math.cos(psi)), scale(e2, Math.sin(psi)));
    const metrics = sectorFractions(field, kVec, 1);
    return {
      theta,
      psi,
      kVec,
      e1,
      e2,
      eF,
      eG,
      eFUnit: normalize(eF),
      eGUnit: normalize(eG),
      field,
      metrics,
    };
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const { e1, e2, eFUnit, eGUnit, field, metrics } = geometry();
    const yaw = degToRad(state.yawDeg);
    const pitch = degToRad(state.pitchDeg);
    const centerX = width * 0.44;
    const centerY = height * 0.52;
    const scaleValue = Math.min(width, height) * 0.29;
    const smallFont =
      width < 540 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";

    const screen = (vector) => {
      const projected = project(vector, yaw, pitch);
      return [centerX + projected.x * scaleValue, centerY + projected.y * scaleValue];
    };
    const origin = screen([0, 0, 0]);

    if (state.showPlane) {
      const a = 1.15;
      const plane = [
        add(scale(e1, a), scale(e2, a)),
        add(scale(e1, -a), scale(e2, a)),
        add(scale(e1, -a), scale(e2, -a)),
        add(scale(e1, a), scale(e2, -a)),
      ].map(screen);
      polygon(ctx, plane, {
        fill: palette.panel,
        stroke: palette.grid,
        width: 1,
      });
    }

    const vectorArrow = (vector, color, length = 1, labelText = "") => {
      const tip = screen(scale(vector, length));
      arrow(ctx, origin[0], origin[1], tip[0], tip[1], {
        color,
        width: 2,
        head: 8,
      });
      if (state.showLabels && labelText) {
        richLabel(ctx, labelText, tip[0] + 8, tip[1] - 8, {
          color,
          font: smallFont,
        });
      }
      return tip;
    };

    const zTip = screen([0, 0, 1.45]);
    line(ctx, [origin, zTip], { color: palette.muted, width: 1.2 });
    label(ctx, "z (Hertz axis)", zTip[0] + 8, zTip[1] - 8, {
      color: palette.muted,
      font: smallFont,
    });

    vectorArrow(eGUnit, palette.g, 1.18, "e_{G} (TE)");
    vectorArrow(eFUnit, palette.f, 1.18, "e_{F} (TM)");
    vectorArrow(geometry().kVec, palette.muted, 1.35, "k");

    const fieldTip = vectorArrow(field, palette.accent, 1.25, "E");

    if (state.showProjections) {
      const gProjection = scale(eGUnit, dot(field, eGUnit));
      const fProjection = scale(eFUnit, dot(field, eFUnit));
      const gTip = screen(scale(gProjection, 1.25));
      const fTip = screen(scale(fProjection, 1.25));
      line(ctx, [fieldTip, gTip], {
        color: palette.g,
        width: 1.1,
        dash: [4, 4],
      });
      line(ctx, [fieldTip, fTip], {
        color: palette.f,
        width: 1.1,
        dash: [4, 4],
      });
    }

    label(ctx, "transverse plane", screen(scale(e1, 1.3))[0] + 8, screen(scale(e1, 1.3))[1] + 18, {
      color: palette.muted,
      font: smallFont,
    });

    const barX = 24;
    const barY = height - 38;
    const barWidth = Math.min(280, width * 0.38);
    const barHeight = 12;
    ctx.save();
    ctx.fillStyle = palette.panel;
    ctx.fillRect(barX, barY, barWidth, barHeight);
    ctx.fillStyle = palette.f;
    ctx.fillRect(barX, barY, barWidth * metrics.fFraction, barHeight);
    ctx.fillStyle = palette.g;
    ctx.fillRect(
      barX + barWidth * metrics.fFraction,
      barY,
      barWidth * metrics.gFraction,
      barHeight,
    );
    ctx.restore();
    label(
      ctx,
      `F/TM ${formatPercent(metrics.fFraction)}   G/TE ${formatPercent(
        metrics.gFraction,
      )}`,
      barX,
      barY - 10,
      { color: palette.fg, font: smallFont },
    );

    if (width >= 600) {
      label(
        ctx,
        "Whittaker TE/TM decomposition of the same transverse field",
        24,
        22,
        { color: palette.muted, font: smallFont },
      );
    }
  }

  function readoutValues() {
    const { metrics } = geometry();
    setText(root, "psi", formatFixed(state.psiDeg, 1));
    setText(root, "theta", formatFixed(state.thetaDeg, 1));
    setText(root, "p-tm", formatPercent(metrics.fFraction));
    setText(root, "p-te", formatPercent(metrics.gFraction));
    setText(root, "sum", formatPercent(metrics.fFraction + metrics.gFraction));
    setText(root, "tm-z", formatFixed(metrics.tmZ, 3));
    setText(root, "te-z", formatFixed(metrics.teZ, 3));
    setText(root, "recon", formatExp(metrics.reconstructionError, 2));
    setReadout(
      root,
      `ψ = ${formatFixed(state.psiDeg, 1)}° · P_TM = ${formatPercent(
        metrics.fFraction,
      )} · P_TE = ${formatPercent(metrics.gFraction)} · reconstruction error ${formatExp(
        metrics.reconstructionError,
        2,
      )}`,
    );
  }

  bindRange(
    root,
    "psi",
    (value) => {
      state.psiDeg = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${value.toFixed(1)}°`,
  );
  bindRange(
    root,
    "theta",
    (value) => {
      state.thetaDeg = value;
      view.invalidate();
      readoutValues();
    },
    (value) => `${value.toFixed(1)}°`,
  );
  bindRange(
    root,
    "yaw",
    (value) => {
      state.yawDeg = value;
      view.invalidate();
    },
    (value) => `${value.toFixed(0)}°`,
  );
  bindRange(
    root,
    "pitch",
    (value) => {
      state.pitchDeg = value;
      view.invalidate();
    },
    (value) => `${value.toFixed(0)}°`,
  );
  bindCheckbox(root, "show-plane", (checked) => {
    state.showPlane = checked;
    view.invalidate();
  });
  bindCheckbox(root, "show-projections", (checked) => {
    state.showProjections = checked;
    view.invalidate();
  });
  bindCheckbox(root, "show-labels", (checked) => {
    state.showLabels = checked;
    view.invalidate();
  });

  bindAction(root, "reset", () => {
    state.psiDeg = 37;
    state.thetaDeg = 35;
    state.yawDeg = 35;
    state.pitchDeg = 20;
    state.showPlane = true;
    state.showProjections = true;
    state.showLabels = true;
    for (const [name, value] of Object.entries({
      psi: "37",
      theta: "35",
      yaw: "35",
      pitch: "20",
    })) {
      const input = $(root, `[data-control="${name}"]`);
      const output = $(root, `[data-output="${name}"]`);
      if (input) input.value = value;
      if (output) output.value = `${value}°`;
    }
    for (const name of ["show-plane", "show-projections", "show-labels"]) {
      const input = $(root, `[data-control="${name}"]`);
      if (input) input.checked = true;
    }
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
