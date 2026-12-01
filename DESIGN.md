# Design reference: charliebaker.co.uk

This is the look of the site as built. Use it when mocking up anything new, on the canvas or elsewhere (a new page, a CV, a social post), so everything stays consistent.

Right now these values are written directly into each page's styles. They are not yet shared tokens, so a change has to be made on every page that uses it. Turning them into one set of tokens with reusable components is the planned next step (see the end of this file).

## Colour

| Role | Value | Use |
|---|---|---|
| Ink | `#121212` | Headings, primary buttons, selected states |
| Body text | `#55555B` | Paragraphs |
| Muted | `#6F6F74` | Eyebrows, captions, meta |
| Faint | `#8A8A90` | Placeholders, disabled |
| Line | `#E2E2E5` | Hairlines: the grid lines around every section, dividers |
| Surface | `#FFFFFF` | Page background |
| Soft fill | `#F2F3F5` / `#F7F7F8` | Tiles, chips, hover backgrounds |
| Blue | `#1A28F3` | Start of the gradient, links and accents |
| Signature gradient | `linear-gradient(90deg, #1A28F3 0%, #C0ABF0 38%, #D6A6E5 68%, #F15CB7 100%)` | Used as a text fill on one or two key words per heading ("Let's talk.", "I design,"), never on whole paragraphs |

## Type

| Role | Font | Desktop | Mobile |
|---|---|---|---|
| Hero heading (H1) | Geist 500, tracking about -2.4px | 64 to 72px, line-height 1.02 | 36px |
| Section heading (H2) | Geist 500, tracking -1.4px | 40 to 44px, line-height 1.05 | 32px |
| Body | Geist 400 | 16 to 18px, line-height 1.6 to 1.65 | 16px |
| Eyebrow / label | Geist Mono 500, uppercase, tracking 1.5px | 12px / 16px | same |
| Handwritten note | Caveat | Only the caption on the About Polaroid | same |

Two fonts do almost all the work: Geist and Geist Mono, from Google Fonts. Don't add new typefaces.

## Layout

- Content is centred, about 1320px max width, with a 24px gutter.
- **The hairline grid:** every section is a full-width row with 1px `#E2E2E5` lines on its left and right edges, so the page reads as one continuous ruled column. New sections must keep this.
- Section padding: 96px top and bottom with 48px sides on desktop. On mobile, 56px top and 24px sides.
- Mobile breakpoint: 760px. Below it everything is one column, the nav becomes a menu button, and filters become sticky horizontally-scrolling chips.

## Shapes and details

- Corners are square by default: buttons, cards, sections, pop-ups. Small radii only on media tiles and chips (6 to 8px) and the profile photo (12px; 10px on mobile).
- Primary button: black `#121212`, white 15px Geist 500 text, 44px tall, 18px side padding, square corners, with an arrow icon where it leads somewhere.
- Category icons are small animated 5×5 dot matrices.
- The hero portrait is a halftone dot rendering. It reacts to hover on desktop and plays on its own on touch screens.

## Media

- Image ratios: 16:9, 4:3 or 1:1 only.
- Work tiles: muted, looping, autoplaying video where there is one (4:3), with a still as the poster frame. Case study boards are 16:9 stills.
- Lead with video. Spread work across clients.
- Source files live in the Drive "Charlie Baker – Portfolio library" (see README).

## Building blocks on the site

Navigation with a "Let's chat" pop-up · Hero · Logo wall · Expertise (sticky list with scroll-spy) · Work grid with category filters · Clients · Content (podcast tiles) · Let's chat booking section · Footer.

## Next step: a real design system

The plan is to turn the values above into named tokens (colour, type, spacing, radius) and each building block into a reusable component on the canvas, with a "Foundations" board that records them and a change log. Then a change made once (say, the button) updates every page and every new mock-up, and the same tokens can feed the code and other documents like CVs.
