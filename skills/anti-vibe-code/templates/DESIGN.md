# DESIGN.md

Read this before any UI work in this project. It keeps taste stable across sessions.
Fill every `[ ]` from the real codebase (existing CSS variables, Tailwind theme, components);
ask the owner only for what the code can't tell you.

## Aesthetic in three words
[ e.g. "calm operations console" ]

## References (what to borrow from each)
| Reference | Borrow |
|---|---|
| [ site or screenshot ] | [ e.g. type scale and density ] |
| [ site or screenshot ] | [ e.g. how screenshots carry the page ] |

## Tokens (source of truth: [ path to the CSS variables / theme file ])
| Role | Light | Dark |
|---|---|---|
| Accent (one only, also the focus ring) | [ ] | [ ] |
| Canvas / surface / elevated surface | [ ] | [ ] |
| Border | [ ] | [ ] |
| Text / muted text (muted must pass 4.5:1) | [ ] | [ ] |
| Success / warning / danger (status only, never decoration) | [ ] | [ ] |

- Type: display [ family, weight, tracking ] · body [ family, 16-20 px, 1.4-1.6 ] · mono [ for IDs, money, timestamps ]
- Spacing scale: [ 4 / 8 / 12 / 16 / 24 / 32 / 48 / 64 ]
- Radius scale: [ e.g. 6 / 10 / 16 ]
- Motion: durations [ 100 / 200 / 300 ms ], one easing [ cubic-bezier(...) ]
- Status colours: [ state → colour → word/icon ]

## Components to reuse (never rebuild)
[ Button, Card, EmptyState, Sheet/Dialog, Select (searchable), Table/stacked cards, Toast, error helper ]

## Banned in this project
- [ the AI-look tells that tempt this project most ]
- [ anything the owner has rejected before, with their words ]

## Product words
| Use | Never |
|---|---|
| [ "staff" ] | [ "driver", "employee" ] |
