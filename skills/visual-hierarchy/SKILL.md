---
name: visual-hierarchy
description: The visual hierarchy rule for any screen, card, page, email, slide or graphic. Load BEFORE designing or reviewing any UI or visual (app screens, cards, profiles, landing pages, social graphics, PDFs), and whenever the user says a design looks flat, cluttered, messy, "not that great", or asks to make it look better. One big element, a couple of medium ones, everything else small.
---

# Visual hierarchy: one big, a few medium, the rest small

Idea credit: a short design reel (designs_by_max, "Design rule in 10 seconds").
The worked example below describes a product card before and after; the original
screenshots are not bundled (they are not ours to redistribute).

## What changed between the two (copy these moves)

| Element | Before (flat) | After (hierarchy) | The move |
|---|---|---|---|
| Product name "EarPods" | big, but competing | **the one big element** | One hero per screen. Make it clearly the largest. |
| Brand "Apple" | same size as the name | tiny label above the name, muted | Context becomes a small eyebrow. |
| Price | same size and white as the name | small, **accent colour** (brand blue) | The key fact gets colour, not size. |
| Description | large, wraps all over | small, tighter, muted | Body copy steps way down. |
| "Add to Bag" button | grey, low contrast | **solid brand blue**, white text | The action is the only filled, saturated thing. |
| Photo | fills the left side | still big, gives space | The image is the other medium element. |

The rule in the reel: **1 big element, then medium, then medium.** Everything else is small and quiet.

## How to apply it (every design)

1. **Pick the ONE thing** the viewer must see first: the level number, the price, the reward, the name, the score. Only one thing gets to be the biggest.
2. **Pick 1-2 medium things**: the photo, the action button, a key stat.
3. **Shrink and mute everything else**: labels, descriptions, metadata, dates. Use smaller size, lighter weight and a muted colour.
4. **Use colour as a pointer, not decoration.** One accent colour, for the key fact (price, XP, discount) and the main action. If everything is coloured, nothing is.
5. **One primary button per view.** It is the only solid, saturated fill. Secondary actions are outline or text.
6. **A label above a value is an eyebrow:** small, uppercase or muted. Never the same size as the value.
7. **Group with space, not boxes.** Related things sit close; separate groups get clear gaps. Remove borders that only exist to separate.
8. **Squint test before shipping.** Blur your eyes at the screenshot. If you can't tell what's most important in one second, it's flat. Fix it.

## Common flat mistakes to catch in review

- Two or three lines under a name, all the same size and weight (e.g. "Level 12 · Gold · 804 points" + "Member since 2022 · Coach").
- A wall of identical cards (ten "10% off" cards that look the same). Group them, show a count, and make the best one the big one.
- Every card has a border, an icon, a title and a subtitle at equal weight.
- Grey or low-contrast main buttons.
- A label and its value at the same size ("Member since" as loud as "FEB 2022").
- Accent colour sprinkled across many elements.

## Still applies

Hierarchy never beats accessibility. Muted text must still pass WCAG AA contrast: 4.5:1 for small text, 3:1 for large. "Small" means at least 12px on phones. Tap targets stay at least 24px. See the anti-vibe-code rulebook, `07-accessibility-floor.md`.
