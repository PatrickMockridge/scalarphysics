# Host Lean proof package

This is a standalone Lean 4 + Mathlib package. It does **not** import or build
the QLF submodule; QLF is used only at the claim/audit/crosswalk layer in the
parent repository.

## Pin

- Toolchain: `leanprover/lean4:v4.34.0-rc1` (`lean-toolchain`)
- Mathlib: `abec794dccc82583e8ac6f31968adf01c264d2da`
  (`lakefile.lean` and `lake-manifest.json`)

Do not run `lake update` in CI. To advance Mathlib, change the revision,
regenerate the manifest, and let the Lean CI job confirm it in its own commit.

## Local commands

From the repository root:

```bash
make lean-setup     # fetch the pinned Mathlib olean cache
make lean-build     # lake build
make lean-audit     # #print axioms + exact-footprint check + registry check
make lean-verify    # build + audit
```

The first `make lean-setup` downloads a large cache. CI is authoritative; the
ordinary `make verify` target is Python/MkDocs-only.

## Adding a theorem

1. Add the module under `ScalarPhysics/`.
2. Import it from `ScalarPhysics.lean`.
3. Add one `#print axioms ScalarPhysics...theorem` line to `Audit.lean`.
4. Build, then record the reviewed footprint:

   ```bash
   cd lean && lake env lean Audit.lean > audit-output.txt
   cd .. && uv run python scripts/lean_audit.py --record --i-reviewed \
     --audit-output lean/audit-output.txt
   ```

5. Add the registry entry in `claims/proof-registry.yml` with the model,
   assumptions, grade, and footprint.
6. Regenerate the docs page with `make proofs-render`.

The audit allows only `propext`, `Classical.choice`, and `Quot.sound`. Any
`sorry`, `admit`, new `axiom`, `native_decide`, `unsafe`, `implemented_by`, or
`extern` fails.

## Layout

| Path | Contents |
|---|---|
| `ScalarPhysics/EM/` | gauge, Whittaker/TE-TM, Proca |
| `ScalarPhysics/Kozyrev/` | pseudo-scalar, force, time-density, relativity |
| `ScalarPhysics/Scalar/` | derivative-coupling no-force, passive two-level no-work, Friis link budget |
| `Audit.lean` | `#print axioms` lines |
| `axiom_footprints.expected.json` | reviewed exact footprints |
| `axioms.expected` | declared axioms; empty |
