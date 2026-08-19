# Module 07 — Object-Oriented Python

## Topics
Classes, objects, `__init__`, instance vs class variables, inheritance,
overriding, encapsulation, abstraction, polymorphism, composition,
`@property`, `classmethod`/`staticmethod`, dunder methods, abstract
classes, SOLID basics.

## Key ideas

- **Class vs object**: a class is a blueprint; an object (instance) is a
  concrete thing built from it.
- **`__init__`**: the constructor — runs when you call `ClassName(...)`,
  sets up instance state.
- **Instance vs class variables**: instance variables (`self.x = ...`)
  are per-object; class variables (defined directly in the class body)
  are shared by all instances unless shadowed.
- **Inheritance & overriding**: `class Dog(Animal):` inherits behavior;
  redefining a method in the subclass *overrides* the parent's version.
  `super().method()` calls the parent's implementation.
- **Encapsulation**: bundling data + behavior, using `_protected` /
  `__private` naming conventions (Python doesn't truly enforce privacy —
  it's convention + name-mangling).
- **Abstraction**: exposing *what* an object does, hiding *how* — via
  abstract base classes (`abc.ABC`).
- **Polymorphism**: different classes respond to the same method call in
  their own way (`shape.area()` works for both `Circle` and `Square`).
- **Composition**: building objects out of *other* objects ("has-a")
  rather than inheriting ("is-a") — often more flexible than deep
  inheritance trees.
- **`@property`**: expose a method as if it were an attribute — lets you
  add validation/computed values without breaking the calling API.
- **`classmethod`/`staticmethod`**: `classmethod` receives the class
  (`cls`), often used for alternate constructors; `staticmethod`
  receives nothing extra, it's just a function namespaced on the class.
- **Dunder methods**: `__str__ __repr__ __eq__ __len__ __add__` etc. let
  your objects work with `print()`, `==`, `len()`, `+`, ...
- **SOLID** (brief): Single responsibility, Open/closed, Liskov
  substitution, Interface segregation, Dependency inversion — guidelines
  for maintainable class design.

## Why this module matters for what's next

This module's mini project builds an `Agent / LLM / Tools / Memory /
Retriever` class hierarchy — a deliberately minimal but *real* skeleton
of an **agentic AI architecture**. Composition (an `Agent` *has-a*
`Memory`, *has* `Tools`, *has-a* `Retriever`) is exactly the pattern
real agent frameworks use.

## Run it

```bash
python3 examples.py
python3 mini_project.py
```
