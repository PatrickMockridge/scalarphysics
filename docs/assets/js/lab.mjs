const DEMOS = Object.freeze({
  "transverse-wave": () => import("./demos/transverse-wave.mjs"),
  "gauge-invariance": () => import("./demos/gauge-invariance.mjs"),
  "te-tm-decomposition": () => import("./demos/te-tm-decomposition.mjs"),
  "proca-longitudinal": () => import("./demos/proca-longitudinal.mjs"),
  "near-far-dipole": () => import("./demos/near-far-dipole.mjs"),
  "tesla-resonator": () => import("./demos/tesla-resonator.mjs"),
  "schumann-cavity": () => import("./demos/schumann-cavity.mjs"),
  "detection-snr": () => import("./demos/detection-snr.mjs"),
  "kozyrev-consistency": () => import("./demos/kozyrev-consistency.mjs"),
  "convergence": () => import("./demos/convergence.mjs"),
  "stargate-evidence": () => import("./demos/stargate-evidence.mjs"),
  "thread-integration": () => import("./demos/thread-integration.mjs"),
});

export async function mountAll(root = document) {
  const hosts = root.querySelectorAll("[data-lab]");
  for (const host of hosts) {
    if (host.dataset.labMounted === "1") continue;
    const id = host.dataset.lab;
    const load = DEMOS[id];
    if (!load) {
      console.warn(`Unknown lab demo: ${id}`);
      continue;
    }
    try {
      const module = await load();
      await module.mount(host);
      host.dataset.labMounted = "1";
    } catch (error) {
      console.error(`Lab demo failed: ${id}`, error);
      host.dataset.labError = "1";
      const message = host.querySelector(".lab-error");
      if (message) {
        message.hidden = false;
        message.textContent = `The interactive canvas could not load: ${
          error instanceof Error ? error.message : String(error)
        }`;
      }
    }
  }
}

function ready() {
  void mountAll();
}

if (typeof document !== "undefined") {
  if (typeof window.document$?.subscribe === "function") {
    window.document$.subscribe(ready);
  } else if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", ready, { once: true });
  } else {
    ready();
  }
}
