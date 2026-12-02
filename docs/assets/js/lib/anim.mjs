const reducedMotion =
  typeof window !== "undefined"
    ? window.matchMedia("(prefers-reduced-motion: reduce)")
    : null;

export function motionAllowed() {
  return !reducedMotion?.matches;
}

export function createAnimator({ onTick, initialPlaying = motionAllowed() }) {
  let playing = Boolean(initialPlaying);
  let frame = 0;
  let last = 0;
  let resumeAfterHidden = false;
  let disposed = false;

  const tick = (now) => {
    frame = 0;
    if (!playing || disposed) return;
    if (!last) last = now;
    const dt = Math.min((now - last) / 1000, 0.05);
    last = now;
    onTick(dt);
    frame = requestAnimationFrame(tick);
  };

  const play = () => {
    if (disposed || playing) return;
    playing = true;
    last = 0;
    frame = requestAnimationFrame(tick);
  };

  const pause = () => {
    playing = false;
    if (frame) cancelAnimationFrame(frame);
    frame = 0;
    last = 0;
  };

  const toggle = () => {
    if (playing) pause();
    else play();
    return playing;
  };

  const step = (dt = 0.08) => {
    onTick(dt);
  };

  const onVisibility = () => {
    if (document.hidden) {
      if (playing) {
        resumeAfterHidden = true;
        pause();
      }
    } else if (resumeAfterHidden) {
      resumeAfterHidden = false;
      play();
    }
  };

  const onReducedMotion = () => {
    if (reducedMotion?.matches) pause();
  };

  document.addEventListener("visibilitychange", onVisibility);
  reducedMotion?.addEventListener("change", onReducedMotion);

  if (playing) frame = requestAnimationFrame(tick);

  return {
    play,
    pause,
    toggle,
    step,
    get playing() {
      return playing;
    },
    dispose() {
      disposed = true;
      pause();
      document.removeEventListener("visibilitychange", onVisibility);
      reducedMotion?.removeEventListener("change", onReducedMotion);
    },
  };
}

export function watchVisibility(element, onChange) {
  if (typeof IntersectionObserver !== "function") {
    return () => {};
  }
  let visible = true;
  const observer = new IntersectionObserver(
    (entries) => {
      const next = entries[0]?.isIntersecting ?? true;
      if (next !== visible) {
        visible = next;
        onChange(visible);
      }
    },
    { threshold: 0.1 },
  );
  observer.observe(element);
  return () => observer.disconnect();
}
