# Components

Body text with a [link](guides/index.md), some `inline code` and a keyboard key.

## Code

```cpp
#include <chrono_compute/device/device.h>

int main() {
    auto device = chrono_compute::Device::create({});
    return device ? 0 : 1;
}
```

## Admonitions

!!! note
    A note keeps the neutral palette.

!!! warning
    A warning for something to watch out for.

## Tabs

=== "C++"

    ```cpp
    auto buffer = device->create_buffer({.size = 1024});
    ```

=== "Python"

    ```python
    buffer = device.create_buffer(size=1024)
    ```

## Table

| Option | Default | Meaning |
| --- | --- | --- |
| `base` | `true` | Load the shared minimal Material restyle |
| `more` | `true` | Show the other lab projects in the footer |
| `social` | `true` | Add the lab social links to the footer |

## Buttons

[Primary](index.md){ .md-button .md-button--primary } [Secondary](index.md){ .md-button }
