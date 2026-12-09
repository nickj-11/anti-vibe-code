# CONSTRAINTS.md

The quality bar for this project, written down so no session can quietly lower it.
Numbers are measured today and held: they may improve, never regress without the owner's yes.

## The floor (always)
- No new `@ts-ignore`, `eslint-disable`, `any`, or skipped/deleted tests.
- No loosened thresholds, timeouts or assertions to make a check pass.
- No stubs, fake data or placeholder copy in shipped code.
- No secrets in the repo; only public keys reach the browser.
- WCAG 2.2 AA on public pages and shared components.

## Budgets (measured on [ date ], method in brackets)
| Budget | Today | Limit |
|---|---|---|
| JS on first load (gzip) [ build output ] | [ ] | [ ] |
| LCP, mobile [ Lighthouse median of 3 on live URL ] | [ ] | [ ] |
| CLS [ same ] | [ ] | under 0.1 |
| axe violations at 375 and 1440 | [ ] | 0 |
| Frame time p95, 3D pages only [ headed Chrome, real GPU ] | [ ] | 16.7 ms desktop / 33 ms phone |

## Checks before push (fast)
- [ the real build command, e.g. `npm run build` ]
- [ the test files covering the area you touched ]

## Checks after push (slow; red means fix forward)
- [ Lighthouse / axe against the preview or live URL ]
- [ visual snapshots of key pages ]

## Risky areas (need a test that proves the specific risk)
- [ payments / refunds ]
- [ auth, roles, row-level security ]
- [ migrations, deletes, imports ]
