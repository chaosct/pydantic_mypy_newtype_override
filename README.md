# Pydantic + mypy plugin crash PoC

Minimal reproducer for a `mypy` internal error in the Pydantic plugin.

The crash requires this combination:

- a `BaseModel` subclass overriding an inherited field
- the override typed with a `NewType`
- that `NewType` defined in the package `__init__.py`
- the subclass importing the `NewType` via `from . import AttrDict`
- a consumer importing the subclass from the package root

## Reproduce

From the repository root:

```bash
uv run mypy consumer.py
```

## Minimal files

- `reduced_case9/__init__.py`
- `reduced_case9/base.py`
- `reduced_case9/broken.py`
- `consumer.py`

## Expected

`mypy` should either accept the code or emit a normal user-facing type error.

## Actual

`mypy` crashes with an internal error from `pydantic.mypy`, starting from:

```text
BaseModel field may only be overridden by another field
```

and then failing with:

```text
AttributeError: attribute 'column' of 'Context' undefined
```

## Notes

Checking the subclass file directly does not fail:

```bash
uv run mypy reduced_case9/broken.py
```

That succeeds, while importing the class through the package root in
`consumer.py` triggers the crash.

`mypy.ini` disables incremental mode so the reproducer stays stable with the
plain `uv run mypy ...` commands above.
