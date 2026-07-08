# dynamo/log-report — fixed Terminal-Bench 2 (Harbor) task

Parse an Apache-style access log (`environment/access.log`) into a small JSON
summary report at `/app/report.json` with three fields: `total_requests`,
`unique_ips`, `top_path`.

## Run

```bash
harbor run -p . -a oracle    # reference solution -> reward 1.0
harbor run -p . -a nop       # no-op agent        -> reward 0.0
```

## Layout

- `task.toml` — TB2 Harbor task definition; `artifacts` is a top-level array pointing to `/app/report.json`.
- `instruction.md` — task statement with four numbered success criteria.
- `environment/Dockerfile` — agent image; base pinned by `@sha256` digest, no leaked solution.
- `environment/access.log` — input log.
- `solution/` — reference oracle (`solve.sh` runs `solve.py`).
- `tests/` — verifier: `test_outputs.py` checks the parsed values (not mere existence); `test.sh` writes reward to `/logs/verifier/reward.txt` and emits `ctrf.json`.

## Verified

`oracle` → reward 1.0 (4/4 tests pass); `nop` → reward 0.0 (4/4 fail). A bugged
solution that writes a wrong `total_requests` is caught (reward 0.0), confirming
the verifier grades real outcomes.
