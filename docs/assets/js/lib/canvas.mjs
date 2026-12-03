export function createCanvasView(canvas, draw) {
  const ctx = canvas.getContext("2d");
  if (!ctx) throw new Error("Canvas 2D is unavailable");
  let width = 0;
  let height = 0;
  let dpr = 1;
  let frame = 0;
  let disposed = false;

  const render = () => {
    frame = 0;
    if (disposed) return;
    draw({ ctx, width, height, dpr });
  };

  const invalidate = () => {
    if (disposed || frame) return;
    frame = requestAnimationFrame(render);
  };

  const resize = () => {
    const rect = canvas.getBoundingClientRect();
    const nextWidth = Math.max(1, rect.width);
    const nextHeight = Math.max(1, rect.height);
    const nextDpr = Math.min(window.devicePixelRatio || 1, 2);
    if (
      Math.abs(nextWidth - width) > 0.5 ||
      Math.abs(nextHeight - height) > 0.5 ||
      nextDpr !== dpr
    ) {
      width = nextWidth;
      height = nextHeight;
      dpr = nextDpr;
      canvas.width = Math.round(width * dpr);
      canvas.height = Math.round(height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    }
    invalidate();
  };

  const resizeObserver =
    typeof ResizeObserver === "function"
      ? new ResizeObserver(resize)
      : null;
  resizeObserver?.observe(canvas);
  window.addEventListener("resize", resize, { passive: true });
  resize();

  return {
    invalidate,
    get width() {
      return width;
    },
    get height() {
      return height;
    },
    dispose() {
      disposed = true;
      if (frame) cancelAnimationFrame(frame);
      frame = 0;
      resizeObserver?.disconnect();
      window.removeEventListener("resize", resize);
    },
  };
}

export function clear(ctx, width, height, color) {
  ctx.save();
  ctx.fillStyle = color;
  ctx.fillRect(0, 0, width, height);
  ctx.restore();
}

export function line(ctx, points, { color, width = 1.5, dash = [] } = {}) {
  if (!points.length) return;
  ctx.save();
  ctx.strokeStyle = color;
  ctx.lineWidth = width;
  ctx.setLineDash(dash);
  ctx.beginPath();
  ctx.moveTo(points[0][0], points[0][1]);
  for (let index = 1; index < points.length; index += 1) {
    ctx.lineTo(points[index][0], points[index][1]);
  }
  ctx.stroke();
  ctx.restore();
}

export function arrow(
  ctx,
  x1,
  y1,
  x2,
  y2,
  { color, width = 2, head = 8 } = {},
) {
  const dx = x2 - x1;
  const dy = y2 - y1;
  const length = Math.hypot(dx, dy);
  if (length < 0.5) return;
  const ux = dx / length;
  const uy = dy / length;
  ctx.save();
  ctx.strokeStyle = color;
  ctx.fillStyle = color;
  ctx.lineWidth = width;
  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();
  ctx.beginPath();
  ctx.moveTo(x2, y2);
  ctx.lineTo(
    x2 - ux * head - uy * head * 0.5,
    y2 - uy * head + ux * head * 0.5,
  );
  ctx.lineTo(
    x2 - ux * head + uy * head * 0.5,
    y2 - uy * head - ux * head * 0.5,
  );
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}

export function circle(
  ctx,
  x,
  y,
  radius,
  { fill, stroke, width = 1.5, dash = [] } = {},
) {
  ctx.save();
  ctx.beginPath();
  ctx.arc(x, y, radius, 0, Math.PI * 2);
  if (fill) {
    ctx.fillStyle = fill;
    ctx.fill();
  }
  if (stroke) {
    ctx.strokeStyle = stroke;
    ctx.lineWidth = width;
    ctx.setLineDash(dash);
    ctx.stroke();
  }
  ctx.restore();
}

export function polygon(ctx, points, { fill, stroke, width = 1.5 } = {}) {
  if (!points.length) return;
  ctx.save();
  ctx.beginPath();
  ctx.moveTo(points[0][0], points[0][1]);
  for (let index = 1; index < points.length; index += 1) {
    ctx.lineTo(points[index][0], points[index][1]);
  }
  ctx.closePath();
  if (fill) {
    ctx.fillStyle = fill;
    ctx.fill();
  }
  if (stroke) {
    ctx.strokeStyle = stroke;
    ctx.lineWidth = width;
    ctx.stroke();
  }
  ctx.restore();
}

export function label(
  ctx,
  text,
  x,
  y,
  {
    color = "#1f2328",
    font = "12px system-ui, sans-serif",
    align = "left",
    baseline = "middle",
  } = {},
) {
  ctx.save();
  ctx.fillStyle = color;
  ctx.font = font;
  ctx.textAlign = align;
  ctx.textBaseline = baseline;
  ctx.fillText(text, x, y);
  ctx.restore();
}

function scaleFont(font, factor) {
  return font.replace(/(\d+(?:\.\d+)?)px/, (_, size) => `${Number(size) * factor}px`);
}

export function richLabel(
  ctx,
  text,
  x,
  y,
  {
    color = "#1f2328",
    font = "12px system-ui, sans-serif",
    align = "left",
    baseline = "middle",
  } = {},
) {
  const runs = [];
  const pattern = /([_^])\{([^}]*)\}/g;
  let cursor = 0;
  let match;
  while ((match = pattern.exec(text))) {
    if (match.index > cursor) {
      runs.push({ text: text.slice(cursor, match.index), script: "base" });
    }
    runs.push({ text: match[2], script: match[1] === "_" ? "sub" : "sup" });
    cursor = pattern.lastIndex;
  }
  if (cursor < text.length) runs.push({ text: text.slice(cursor), script: "base" });

  const size = Number.parseFloat(font) || 12;
  const fonts = runs.map((run) =>
    run.script === "base" ? font : scaleFont(font, 0.72),
  );
  const widths = runs.map((run, index) => {
    ctx.font = fonts[index];
    return ctx.measureText(run.text).width;
  });
  const total = widths.reduce((sum, width) => sum + width, 0);
  let origin = x;
  if (align === "center") origin -= total / 2;
  if (align === "right") origin -= total;

  ctx.save();
  ctx.fillStyle = color;
  ctx.textAlign = "left";
  ctx.textBaseline = baseline;
  runs.forEach((run, index) => {
    const offset = run.script === "sub" ? size * 0.28 : run.script === "sup" ? -size * 0.32 : 0;
    ctx.font = fonts[index];
    ctx.fillText(run.text, origin, y + offset);
    origin += widths[index];
  });
  ctx.restore();
}

export function axes(
  ctx,
  rect,
  {
    gridColor,
    axisColor,
    xTicks = 5,
    yTicks = 4,
    xLabel = "",
    yLabel = "",
    font = "11px system-ui, sans-serif",
    textColor = "#57606a",
  },
) {
  const { x, y, width, height } = rect;
  ctx.save();
  ctx.strokeStyle = gridColor;
  ctx.lineWidth = 1;
  for (let index = 0; index <= xTicks; index += 1) {
    const px = x + (width * index) / xTicks;
    ctx.beginPath();
    ctx.moveTo(px, y);
    ctx.lineTo(px, y + height);
    ctx.stroke();
  }
  for (let index = 0; index <= yTicks; index += 1) {
    const py = y + (height * index) / yTicks;
    ctx.beginPath();
    ctx.moveTo(x, py);
    ctx.lineTo(x + width, py);
    ctx.stroke();
  }
  ctx.strokeStyle = axisColor;
  ctx.beginPath();
  ctx.moveTo(x, y);
  ctx.lineTo(x, y + height);
  ctx.lineTo(x + width, y + height);
  ctx.stroke();
  ctx.restore();
  if (xLabel) {
    label(ctx, xLabel, x + width / 2, y + height + 22, {
      color: textColor,
      font,
      align: "center",
    });
  }
  if (yLabel) {
    label(ctx, yLabel, x - 8, y + height / 2, {
      color: textColor,
      font,
      align: "right",
    });
  }
}
