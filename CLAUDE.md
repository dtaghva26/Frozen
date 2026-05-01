# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Running the Project

```bash
python helloworld.py
```

Requires `pydantic` (`pip install pydantic`). No other dependencies beyond the standard library.

## Known Bug in `__main__`

The `__main__` block at the bottom of `helloworld.py` is broken and will crash at runtime:
- `PartyPlanner()` is called without its required `anna` and `console` arguments.
- `Kingdom(royal_members=..., party_planner=..., console=...)` passes arguments that `Kingdom.__init__` does not accept — it constructs everything internally.

The correct entry point is simply `Kingdom().run()`.

## Architecture

Everything lives in `helloworld.py`. The design demonstrates OOP concepts with a Frozen theme:

- **Abstract layer** — `Princess` (ABC) → `MagicalPrincess` (extends Princess) define the interface hierarchy.
- **Concrete characters** — `Anna(Princess)` owns a `list[Party]`; `Elsa(MagicalPrincess)` uses a name-mangled private method (`__freeze_stuff`) to illustrate Python's name mangling.
- **Data model** — `Party(BaseModel)` uses Pydantic `Field` constraints (title min length 1, at least 1 guest).
- **I/O abstraction** — `Console` wraps `input`/`print`, passed via dependency injection so it could be swapped for testing.
- **Composition root** — `Kingdom` is the DI container; it wires `Console`, `Anna`, `Elsa`, `PartyPlanner`, and `KingdomController` together.
- **Controller** — `KingdomController.run()` drives the interactive menu loop.
