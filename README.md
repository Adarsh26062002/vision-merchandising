# vision-merchandising

A dependency-free Git-submodule fixture used by the **blitzyignore-submodule-test**
superproject to verify that `.blitzyignore` scoping never leaks across submodule
boundaries. This submodule intentionally declares **no `.blitzyignore` of its own**.

## Marker functions

Each marker is a pure, zero-argument function that returns a constant string.
The string is its own verification oracle.

| Function | Module | Returns |
|----------|--------|---------|
| `totals()` | `sales.py` | `vision-merchandising: always included` |
| `report()` | `build/report.py` | `vision-merchandising/build: included (proves no cross-submodule leak)` |

`report()` lives under a `build/` directory. Even though the sibling
**vision-central** submodule declares a `build/**` ignore rule, that rule is
scoped to vision-central's own subtree and must **not** leak here — so
`report()` remains INCLUDED. Its marker ends with `(proves no cross-submodule
leak)`, the suffix that non-leakage gate **G4** asserts.

## Tests

Standard-library `unittest` tests live in `tests/`. They add **no runtime and no
test-framework dependency** — the submodule stays zero-dependency. Each source
module is loaded by file path via `importlib` (see `tests/_loader.py`) so the
non-package layout is handled reliably and no `sys.path` pollution occurs.

| Test file | Covers |
|-----------|--------|
| `tests/test_sales.py` | `sales.py::totals()` — exact value, type, non-empty, determinism, zero-arg signature |
| `tests/test_report.py` | `build/report.py::report()` — the above **plus** the non-leak suffix boundary (gate G4) |

### Run the tests

From the submodule root:

```sh
PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s tests -v
```

Single test:

```sh
python -m unittest tests.test_sales.TestSales.test_totals_returns_marker
```

Optional coverage (developer-only; keep the data file outside the tree):

```sh
COVERAGE_FILE=/tmp/vm_cov/.coverage coverage run -m unittest discover -s tests
coverage report -m
```

## Excluded from tests

Any paths excluded by the superproject's ignore policy are intentionally left
out and are **never** imported, tested, or measured.
