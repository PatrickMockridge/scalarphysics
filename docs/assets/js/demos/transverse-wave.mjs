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
import { formatExp, formatFixed } from "../lib/math.mjs";
import {
  DISPLAY_SPAN,
  crestCount,
  phaseMarker,
  transverseWave,
} from "../lib/physics.mjs";
import { readPalette, watchTheme } from "../lib/theme.mjs";

export function mount(root) {
  const canvas = $("canvas");
  const state = {
    lambda: 8,
    amplitude: 1,
    showB: true,
    time: 0,
  };
  let palette = readPalette();

  const timeScale = 3.5;

  const view = createCanvasView(canvas, draw);

  const animator = createAnimator({
    onTick(dt) {
      state.time += dt;
      view.invalidate();
    },
  });

  function draw({ ctx, width, height }) {
    clear(ctx, width, height, palette.bg);
    const left = Math.max(58, width * 0.1);
    const plotWidth = width - left - Math.max(52, width * 0.08);
    const midY = height * 0.53;
    const ampScale = Math.min(height * 0.28, plotWidth * 0.17);
    const depthScale = Math.min(plotWidth * 0.12, height * 0.15);
    const zWorld = DISPLAY_SPAN;
    const tWorld = state.time * timeScale;

    const project = (u, e, b) => [
      left + u * plotWidth + b * depthScale,
      midY - e * ampScale - b * depthScale * 0.55,
    ];

    const axisColor = palette.muted;
    const gridColor = palette.grid;
    const smallFont = width < 520 ? "10px system-ui, sans-serif" : "12px system-ui, sans-serif";

    line(ctx, [project(0, -1.35, 0), project(0, 1.35, 0)], {
      color: gridColor,
      dash: [4, 5],
    });
    line(ctx, [project(0, 0, 0), project(0, 0, 1.35)], {
      color: gridColor,
      dash: [4, 5],
    });
    line(ctx, [project(-0.04, 0, 0), project(1.05, 0, 0)], {
      color: axisColor,
      width: 1.2,
    });
    label(ctx, "z", ...project(1.09, 0, 0), {
      color: axisColor,
      font: smallFont,
      align: "left",
    });
    label(ctx, "E", ...project(0, 1.52, 0), {
      color: palette.e,
      font: smallFont,
      align: "center",
    });
    label(ctx, "cB", ...project(0, 0, 1.5), {
      color: palette.b,
      font: smallFont,
      align: "center",
    });

    const fronts = crestCount({ lambda: state.lambda, span: zWorld }) + 1;
    for (let index = 0; index <= fronts; index += 1) {
      const zFront =
        ((index * state.lambda + tWorld) % zWorld + zWorld) % zWorld;
      const u = zFront / zWorld;
      line(ctx, [project(u, -1.25, 0), project(u, 1.25, 0)], {
        color: gridColor,
        width: 1,
        dash: [3, 6],
      });
    }

    line(
      ctx,
      [project(0, state.amplitude, 0), project(1, state.amplitude, 0)],
      { color: palette.muted, width: 0.8, dash: [2, 5] },
    );
    line(
      ctx,
      [project(0, -state.amplitude, 0), project(1, -state.amplitude, 0)],
      { color: palette.muted, width: 0.8, dash: [2, 5] },
    );

    const ePoints = [];
    const bPoints = [];
    const samples = 180;
    for (let index = 0; index <= samples; index += 1) {
      const u = index / samples;
      const wave = transverseWave({
        lambda: state.lambda,
        amplitude: state.amplitude,
        z: u * zWorld,
        t: tWorld,
      });
      ePoints.push(project(u, wave.eX, 0));
      bPoints.push(project(u, 0, wave.cBy));
    }

    if (state.showB) {
      line(ctx, bPoints, { color: palette.b, width: 1.8, dash: [7, 4] });
    }
    line(ctx, ePoints, { color: palette.e, width: 2.2 });

    const arrowCount = 11;
    for (let index = 0; index < arrowCount; index += 1) {
      const u = (index + 0.5) / arrowCount;
      const wave = transverseWave({
        lambda: state.lambda,
        amplitude: state.amplitude,
        z: u * zWorld,
        t: tWorld,
      });
      const base = project(u, 0, 0);
      const eTip = project(u, wave.eX, 0);
      arrow(ctx, base[0], base[1], eTip[0], eTip[1], {
        color: palette.e,
        width: 1.2,
        head: 4,
      });
      if (state.showB) {
        const bTip = project(u, 0, wave.cBy);
        arrow(ctx, base[0], base[1], bTip[0], bTip[1], {
          color: palette.b,
          width: 1.1,
          head: 4,
        });
      }
    }

    const markerU = phaseMarker({ t: tWorld, span: zWorld }) / zWorld;
    const marker = project(markerU, 0, 0);
    circle(ctx, marker[0], marker[1], 4.5, {
      fill: palette.accent,
      stroke: palette.bg,
      width: 1.5,
    });
    label(ctx, "phase", marker[0] + 8, marker[1] - 8, {
      color: palette.accent,
      font: smallFont,
    });

    label(
      ctx,
      width < 600
        ? "Transverse plane wave"
        : "Transverse vacuum plane wave · phase animation is time-compressed",
      left,
      20,
      { color: palette.muted, font: smallFont },
    );
  }

  function readoutValues() {
    const wave = transverseWave({
      lambda: state.lambda,
      amplitude: state.amplitude,
      z: 0.65 * DISPLAY_SPAN,
      t: state.time * timeScale,
    });
    const k = wave.k;
    const omega = wave.omega;
    const period = (2 * Math.PI) / omega;
    const crests = crestCount({ lambda: state.lambda, span: DISPLAY_SPAN });
    setText(root, "lambda", formatFixed(state.lambda, 1));
    setText(root, "crests", String(crests));
    setText(root, "k", formatFixed(k, 4));
    setText(root, "omega", formatFixed(omega, 4));
    setText(root, "period", formatFixed(period, 3));
    setText(root, "probe-e", formatFixed(wave.eX, 3));
    setText(root, "probe-b", formatFixed(wave.cBy, 3));
    setReadout(
      root,
      `λ = ${formatFixed(state.lambda, 1)} display units · ${crests} crests in the window · k = ${formatFixed(
        k,
        3,
      )} · E₀ = ${formatFixed(state.amplitude, 2)} · Eₓ and cB_y remain transverse`,
    );
  }

  const lambdaInput = bindRange(
    root,
    "lambda",
    (value) => {
      state.lambda = value;
      view.invalidate();
      readoutValues();
    },
    (value) => formatFixed(value, 1),
  );
  const amplitudeInput = bindRange(
    root,
    "amplitude",
    (value) => {
      state.amplitude = value;
      view.invalidate();
      readoutValues();
    },
    (value) => formatFixed(value, 2),
  );
  const showBInput = bindCheckbox(root, "show-b", (checked) => {
    state.showB = checked;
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
    animator.step(0.08);
    readoutValues();
  });
  bindAction(root, "reset", () => {
    state.lambda = 8;
    state.amplitude = 1;
    state.showB = true;
    state.time = 0;
    lambdaInput.value = "8";
    amplitudeInput.value = "1";
    showBInput.checked = true;
    const lambdaOutput = $('[data-output="lambda"]');
    const amplitudeOutput = $('[data-output="amplitude"]');
    if (lambdaOutput) lambdaOutput.value = "8.0";
    if (amplitudeOutput) amplitudeOutput.value = "1.00";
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
