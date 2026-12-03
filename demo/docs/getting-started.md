# Getting started

Demo Project runs on Linux, macOS and Windows with Python 3.10 or newer.

## Install

=== "pip"

    ```
    pip install demo-project
    ```

=== "Source"

    ```
    git clone https://example.com/demo-project.git
    cmake -S demo-project -B build -G Ninja
    cmake --build build
    ```

!!! tip
    Use a virtual environment so the demo package stays out of the system Python.

## Check the install

```python
import demo

print(demo.__version__)
```

Press ++ctrl+c++ to stop a running example.
