# Euclid's Elements — Book I dataset

## Source

David E. Joyce, *Euclid's Elements*, Book I, Clark University:

- [Book I: definitions, postulates, common notions and propositions](https://math.clarku.edu/~djoyce/java/elements/bookI/bookI.html)
- [Proposition I.1](https://math.clarku.edu/~djoyce/java/elements/bookI/propI1.html)
- [Proposition I.47](https://math.clarku.edu/~djoyce/java/elements/bookI/propI47.html)

Each proposition I.n has its own source page at `https://math.clarku.edu/~djoyce/java/elements/bookI/propIn.html`, where `n` is replaced by the proposition number.

## Dataset conventions

| Identifier | Meaning |
| --- | --- |
| `I.Def.1`–`I.Def.23` | Book I definitions |
| `P1`–`P5` | Geometric postulates |
| `CN1`–`CN5` | Common notions |
| `I.1`–`I.48` | Book I propositions |

Titles and descriptions are concise English paraphrases of the statements. Dependencies are the numbered references shown alongside the proof on each proposition's source page, with duplicate references removed. The references are editorial annotations, not original numbering added by Euclid to each step. Definitions, postulates and common notions are treated as foundational nodes with no incoming proof dependencies.

Unnumbered references to common notions are not assigned an invented number. Implicit assumptions, such as the existence of the circle intersection in I.1, are not represented as explicit edges, so this is a historical dependency map rather than a complete modern axiomatization. The separate corollary following I.15 is not modeled as an additional proposition.

The dataset currently represents statements and direct dependencies only. Animated proof steps will be implemented separately.
