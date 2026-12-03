# Reference

## Scene

| Field | Type | Default | Meaning |
| --- | --- | --- | --- |
| `gravity` | `tuple[float, float, float]` | `(0, 0, -9.81)` | Acceleration in m/s² |
| `substeps` | `int` | `1` | Solver substeps per call to `step` |
| `seed` | `int` | `0` | Seed for any randomized contact ordering |

## Box

`size`
:   Edge lengths in meters. Every component must be positive.

`mass`
:   Mass in kilograms. Inertia comes from the size and a uniform density.

`position`
:   Center of mass at the start of the simulation, in meters.
