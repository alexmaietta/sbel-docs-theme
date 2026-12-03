# First simulation

This guide drops a box onto a plane and prints its height every 10 ms.

## Build the scene

```python
import demo

scene = demo.Scene(gravity=(0.0, 0.0, -9.81))
ground = scene.add(demo.Plane(normal=(0.0, 0.0, 1.0)))
box = scene.add(demo.Box(size=(1.0, 1.0, 1.0), mass=2.0, position=(0.0, 0.0, 2.0)))
```

## Step it

```python
for i in range(1000):
    scene.step(1e-3)
    if i % 10 == 0:
        print(f"{i * 1e-3:.2f} s  {box.position[2]:.3f} m")
```

!!! note
    A smaller step size gives a smoother contact response at the cost of more steps.

!!! warning
    Steps larger than 5 ms can let the box tunnel through the plane.

## What to try next

- Change the box mass and watch the settle time.
- Add a second box on top of the first.
- Read the contact forces with `scene.contacts()`.
