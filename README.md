# CycleAccurate_CPU

CPU timing simulator. This is an educational baseline implementation in Python, not a hardware-validated simulator.

## Architecture

Independent instruction latencies enter a width-limited issue stage; completion timestamps feed in-order retirement. IPC is retired instructions divided by elapsed cycles.

```mermaid
flowchart LR
 A[Workload or request] --> B[Architecture model]
 B --> C[State or timing result]
```

## Quick start

Requires Python 3.10+; no third-party dependencies.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/CycleAccurate_CPU.git
cd CycleAccurate_CPU
python demo.py
python -m unittest discover -v
```

## Example

```python
from model import simulate
print(simulate([1,3,1,2,1],2))
```

## Repository layout

- `model.py`: reference model and public API.
- `demo.py`: executable example; edit inputs to explore behavior.
- `test_model.py`: deterministic reference test.
- `docs/architecture.md`: broader planned architecture and metrics.
- `.github/workflows/tests.yml`: automated unit-test workflow.

## Limitations and future work

No register dependencies, finite ROB, branch recovery or ISA execution. No benchmark or hardware validation is claimed. The architecture document describes the broader intended scope, not implemented features.
