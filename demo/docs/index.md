---
hide:
  - toc
---

<div class="sbel-hero" markdown>

# Demo Project

<p class="sbel-hero__lead">A fictional simulation library that shows the SBEL docs theme. The header, footer, logo and lab links come from the <code>sbel</code> plugin, and the rest is plain MkDocs Material.</p>

<p class="sbel-hero__actions">
<a class="md-button md-button--primary" href="getting-started/">Get started</a>
<a class="md-button" href="guides/">Guides</a>
<a class="md-button" href="reference/">Reference</a>
</p>

</div>

<div class="grid cards" markdown>

-   **Install**

    ---

    Install from PyPI or build from source with CMake, then run the first example in a few minutes.

    [Getting started](getting-started.md){ .md-button }

-   **Learn**

    ---

    Walk through a full simulation, from building a scene to stepping it and reading results back.

    [First simulation](guides/first-simulation.md){ .md-button }

-   **Look up**

    ---

    Every type, option and default in one place, with the units and valid ranges for each field.

    [Reference](reference/index.md){ .md-button }

</div>

## Quick look

=== "Python"

    ```python
    import demo

    scene = demo.Scene(gravity=(0.0, 0.0, -9.81))
    scene.add(demo.Box(size=(1.0, 1.0, 1.0), mass=2.0))
    for _ in range(100):
        scene.step(1e-3)
    ```

=== "C++"

    ```cpp
    #include <demo/scene.h>

    int main() {
        demo::Scene scene({.gravity = {0.0, 0.0, -9.81}});
        scene.add(demo::Box{.size = {1.0, 1.0, 1.0}, .mass = 2.0});
        for (int i = 0; i < 100; ++i) {
            scene.step(1e-3);
        }
    }
    ```
