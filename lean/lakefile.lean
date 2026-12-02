import Lake
open Lake DSL

package scalarphysics where
  leanOptions := #[
    ⟨`autoImplicit, false⟩,
    ⟨`warningAsError, true⟩
  ]

-- Pinned to the same Mathlib revision as the QLF donor checkout. Advance this
-- deliberately: update the revision, regenerate lake-manifest.json, and let
-- the Lean CI job confirm the new pin.
require mathlib from git
  "https://github.com/leanprover-community/mathlib4.git" @
  "abec794dccc82583e8ac6f31968adf01c264d2da"

@[default_target]
lean_lib ScalarPhysics where
  srcDir := "."
