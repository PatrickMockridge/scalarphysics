import { clear, createCanvasView, label, line } from "../lib/canvas.mjs";
import { createAnimator, watchVisibility } from "../lib/anim.mjs";
import {
  $,
  bindAction,
  bindCheckbox,
  bindRange,
  setReadout,
  setText,
} from "../lib/dom.mjs";
import { TAU, formatExp, formatFixed } from "../lib/math.mjs";
import { gaugeRepresentatives } from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    gaugeAmplitude: 0.3,
    e0: 1,
    showPotentials: true,
    showFields: true,
    time: 0,
  };
  let palette = readPalette();
  const view = createCanvasView(canvas, draw);

  const animator = createAnimator({
    onTick(dt) {
      state.time += dt;
      view.invalidate();
    },
  });

  function thetaAt(u) {
    return TAU * u - state.time * 1.4;
  }

  function fieldsForGauge(theta, shifted) {
    // Theta derivatives of the two representatives. With c = k = omega = 1:
    // E_x = omega dA_x/dtheta, E_z = omega(dA_z/dtheta - d(phi/c)/dtheta),
    // cB_y = omega dA_x/dtheta.
    const omega = 1;
    const reps = gaugeRepresentatives(theta, {
      e0: state.e0,
      omega,
      lambdaAmplitude: state.gaugeAmplitude,
    });
    const dAX = (state.e0 / omega) * Math.cos(theta);
    const dAZ = shifted ? -state.gaugeAmplitude * Math.sin(theta) : 0;
    const dPhiC = shifted ? -state.gaugeAmplitude * Math.sin(theta) : 0;
    const eX = omega * dAX;
    const eZ = omega * (dAZ - dPhiC);
    const cBy = omega * dAX;
    return { reps, eX, eZ, cBy };
  }

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const marginX = Math.max(62, width * 0.09);
    const panelWidth = width - marginX - 36;
    const gap = 48;
    const panelHeight = (height - 105 - gap) / 2;
    const smallFont =
      width < 540 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";
    const upper = {
      x: marginX,
      y: 42,
      width: panelWidth,
      height: panelHeight,
    };
    const lower = {
      x: marginX,
      y: upper.y + upper.height + gap,
      width: panelWidth,
      height: panelHeight,
    };

    drawPanel(
      ctx,
      upper,
      "potentials depend on gauge",
      smallFont,
      [
        { color: palette.e, dash: [], width: 2 },
        { color: palette.b, dash: [6, 4], width: 2 },
        { color: palette.accent, dash: [2, 4], width: 2 },
      ],
      (u) => {
        const reps = gaugeRepresentatives(thetaAt(u), {
          e0: state.e0,
          omega: 1,
          lambdaAmplitude: state.gaugeAmplitude,
        });
        return [reps.aX, reps.aZShifted, reps.phiCShifted];
      },
      state.showPotentials,
    );

    drawPanel(
      ctx,
      lower,
      "fields are identical in both gauges",
      smallFont,
      [
        { color: palette.e, dash: [], width: 2.6 },
        { color: palette.b, dash: [6, 4], width: 2.2 },
      ],
      (u) => {
        const theta = thetaAt(u);
        const transverse = fieldsForGauge(theta, false);
        const shifted = fieldsForGauge(theta, true);
        return [transverse.eX, shifted.cBy];
      },
      state.showFields,
    );

    label(ctx, "θ = kz − ωt", upper.x + upper.width / 2, upper.y - 16, {
      color: palette.muted,
      font: smallFont,
      align: "center",
    });
    label(
      ctx,
      "θ = kz − ωt",
      lower.x + lower.width / 2,
      lower.y + lower.height + 28,
      {
        color: palette.muted,
        font: smallFont,
        align: "center",
      },
    );
  }

  function drawPanel(ctx, rect, title, font, specs, sampler, visible) {
    const { x, y, width, height } = rect;
    const range = 1.55;
    line(ctx, [[x, y + height / 2], [x + width, y + height / 2]], {
      color: palette.grid,
      width: 1,
    });
    for (let index = 0; index <= 4; index += 1) {
      const px = x + (width * index) / 4;
      line(ctx, [[px, y], [px, y + height]], {
        color: palette.grid,
        width: 1,
        dash: [3, 5],
      });
    }
    label(ctx, title, x, y - 10, {
      color: palette.fg,
      font,
    });
    if (!visible) return;

    const samples = 180;
    const series = specs.map((spec) => ({ ...spec, points: [] }));
    for (let index = 0; index <= samples; index += 1) {
      const u = index / samples;
      const values = sampler(u);
      values.forEach((value, seriesIndex) => {
        const py = y + height / 2 - (value / range) * (height / 2);
        series[seriesIndex].points.push([x + u * width, py]);
      });
    }
    series.forEach((item) => {
      line(ctx, item.points, {
        color: item.color,
        width: item.width ?? 1.8,
        dash: item.dash ?? [],
      });
    });

    label(ctx, "+", x - 12, y + 8, {
      color: palette.muted,
      font,
      align: "center",
    });
    label(ctx, "−", x - 12, y + height - 6, {
      color: palette.muted,
      font,
      align: "center",
    });
  }

  function diagnostics() {
    let maxE = 0;
    let maxB = 0;
    let maxPhi = 0;
    let maxAz = 0;
    const samples = 128;
    for (let index = 0; index < samples; index += 1) {
      const theta = (TAU * index) / samples;
      const transverse = fieldsForGauge(theta, false);
      const shifted = fieldsForGauge(theta, true);
      maxE = Math.max(maxE, Math.abs(transverse.eX - shifted.eX));
      maxB = Math.max(maxB, Math.abs(transverse.cBy - shifted.cBy));
      maxPhi = Math.max(maxPhi, Math.abs(shifted.reps.phiCShifted));
      maxAz = Math.max(maxAz, Math.abs(shifted.reps.aZShifted));
    }
    return { maxE, maxB, maxPhi, maxAz };
  }

  function readoutValues() {
    const values = diagnostics();
    setText(root, "gauge-amplitude", formatFixed(state.gaugeAmplitude, 2));
    setText(root, "e0", formatFixed(state.e0, 2));
    setText(root, "d-e", formatExp(values.maxE, 2));
    setText(root, "d-cb", formatExp(values.maxB, 2));
    setText(root, "d-phi", formatFixed(values.maxPhi, 3));
    setText(root, "d-az", formatFixed(values.maxAz, 3));
    setReadout(
      root,
      `λ_A = ${formatFixed(state.gaugeAmplitude, 2)} · max |ΔE| = ${formatExp(
        values.maxE,
        2,
      )} · max |ΔcB| = ${formatExp(values.maxB, 2)} · potentials differ by ${formatFixed(
        values.maxPhi,
        2,
      )}`,
    );
  }

  const gaugeInput = bindRange(
    root,
    "gauge-amplitude",
    (value) => {
      state.gaugeAmplitude = value;
      view.invalidate();
      readoutValues();
    },
    (value) => formatFixed(value, 2),
  );
  const e0Input = bindRange(
    root,
    "e0",
    (value) => {
      state.e0 = value;
      view.invalidate();
      readoutValues();
    },
    (value) => formatFixed(value, 2),
  );
  const showPotentialsInput = bindCheckbox(
    root,
    "show-potentials",
    (checked) => {
      state.showPotentials = checked;
      view.invalidate();
    },
  );
  const showFieldsInput = bindCheckbox(root, "show-fields", (checked) => {
    state.showFields = checked;
    view.invalidate();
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
    state.gaugeAmplitude = 0.3;
    state.e0 = 1;
    state.showPotentials = true;
    state.showFields = true;
    state.time = 0;
    gaugeInput.value = "0.3";
    e0Input.value = "1";
    showPotentialsInput.checked = true;
    showFieldsInput.checked = true;
    const gaugeOutput = $('[data-output="gauge-amplitude"]');
    const e0Output = $('[data-output="e0"]');
    if (gaugeOutput) gaugeOutput.value = "0.30";
    if (e0Output) e0Output.value = "1.00";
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
