# CycleAccurate_CPU

Educational Python architecture reference model.

## Architecture and algorithm

Instruction latencies → width-limited issue → completion timestamps → in-order retirement

```text
Instruction latencies → width-limited issue → completion timestamps → in-order retirement
```

## Run locally

Python 3.10 or newer; standard library only.

```bash
git clone https://github.com/Skanda-Mandya-Kumar/CycleAccurate_CPU.git
cd CycleAccurate_CPU
python demo.py
python -m unittest discover -v
```

## Files and configuration

- model.py: simulation API; parameters are passed through constructors or functions.
- demo.py: example workload; modify its arguments to explore the model.
- test_model.py: deterministic reference test.
- docs/architecture.md: planned broader design.
- .github/workflows/tests.yml: CI test configuration.

## Scope and limitations

IPC = retired / cycles. Independent instructions only; no ROB or ISA execution. No benchmarking or hardware validation is claimed. Broader architecture features are planned, not implemented.
