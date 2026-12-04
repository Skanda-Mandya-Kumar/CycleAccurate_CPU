# CPU pipeline

Status: planned architecture; implementation and validation pending.

## Data flow

```text
Trace → fetch → decode → rename → issue → execute → retire
```

## Metrics

IPC, CPI, stalls.

## Validation strategy

Use deterministic synthetic workloads, hand-computed reference cases, boundary tests and reproducible parameter sweeps. Distinguish modeled estimates from hardware measurements. Document assumptions and unsupported features before reporting results.
