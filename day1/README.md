# day1

A HolyPHP program.

## Commands

```
hphp install      # fetch the dependencies from hphp.yaml into .hphp/packages/
hphp run          # run src/main.hphp
hphp test         # run every tests/*.hphp (a test passes when it exits 0)
hphp build        # build a native executable
```

## Layout

| Path | What |
|---|---|
| `hphp.yaml` | name, version, entry file and dependencies (`require`, `require-dev`) |
| `hphp.lock` | exact versions and checksums, written by `hphp install`; commit it |
| `src/` | the code; `src/main.hphp` is the entry file |
| `tests/` | test programs run by `hphp test` |
| `.hphp/` | installed dependencies (`.hphp/packages/`), recreated by `hphp install`; not committed |
