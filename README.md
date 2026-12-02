# charliebaker.co.uk

Charlie Baker's portfolio website. This file explains where everything lives and how a change goes live. It's written for Charlie and for any AI helping him (Claude or otherwise). Read it before changing anything.

## Where everything lives

| What | Where |
|---|---|
| Live website | https://charliebaker.co.uk (www redirects to it) |
| Design (source of truth) | Claude Design canvas "Design": https://claude.ai/artifact/3bo6Gwzo4J2n11LjJN95kS (slug `150df855-92e5-433c-b45a-c2209fb9ab97`, "Site" page) |
| Code and hosting | This GitHub repo, `charliedrewl/charliebaker.co.uk`, published by GitHub Pages from the `main` branch |
| Copy on Charlie's Mac | `~/Sites/charliebaker.co.uk` (a clone of this repo) |
| Domain | charliebaker.co.uk at GoDaddy. DNS: four A records (185.199.108.153, .109, .110, .111) and `www` CNAME to `charliedrewl.github.io`. Leave the `_domainconnect` and `_dmarc` records alone |
| HTTPS | Free Let's Encrypt certificate from GitHub Pages, renews by itself. "Enforce HTTPS" is on |
| Bookings | Cal.com, `cal.com/charlie-baker/intro`, embedded on the site by `cal-embed.js` |
| YouTube | https://www.youtube.com/@CharlieGBaker |
| Work library (videos, stills, images, logos) | Google Drive (charlie@drewl.com) › "Charlie Baker – Portfolio library": https://drive.google.com/drive/folders/17cJaNZgjlY5B9b1g8MnADBP9PpCzuDSZ. Start with its README and "00 – Index.csv" |
| CVs and profiles | Same Drive library, folder "08 – CV & profiles" |

## What's in this repo

| Path | What it is |
|---|---|
| `index.html`, `about/`, `work/`, `clients/` | The live pages. **Generated. Don't edit by hand**: they're rebuilt from `_source/pages` |
| `assets/` | Images, videos and logos the pages use |
| `support.js` | The Claude Design runtime the pages need to run. Don't edit |
| `cal-embed.js` | Swaps the design's booking panel for the real Cal.com calendar (section and pop-up) |
| `_source/pages/` | Copies of the canvas pages: 4 desktop pages, plus 4 mobile boards kept as a backup |
| `_tools/build.py` | Turns `_source/pages` into the live pages |
| `_tools/make_mobile.py` | Refreshes the 4 mobile boards from the desktop pages |
| `DESIGN.md` | The look: colours, type, spacing, components and rules |
| `WORKING-ON-THE-SITE.md` | The detailed working guide for Claude: tools, publishing, gotchas |
| `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml`, `404.html` | Hosting files. Leave them alone |

## How a change goes live

1. **Design it on the canvas.** Make the change on the page board in Claude Design. Try-outs go on a new board next to the original, never on an approved board. Charlie picks the direction, then it's made on the real board.
2. **Update the mobile board too.** Each page has a "· Mobile" board next to it, a 390px-wide copy of the desktop page. When a desktop page changes, run `python3 _tools/make_mobile.py` and upload the refreshed mobile files to the canvas, or the two drift apart.
3. **Copy the page into this repo.** Save the changed `Charlie-Baker-<page>.dc.html` files from the canvas into `_source/pages/`. Copy any new images or videos from the canvas `assets/` folder into `assets/` at the same path.
4. **Build.** From the top of the repo, run `python3 _tools/build.py`. It must end with "All good". If it lists missing assets or new uploaded images, fix those first.
5. **Check.** Look at the changed pages locally at desktop (1440), laptop (1024) and phone (390) widths, with no console errors.
6. **Publish.** Commit with a plain message saying what changed, then push to `main`. The site updates in about a minute. Browsers can cache the old version for up to 10 minutes.

Small text-only fixes still go through the canvas first, so the design and the site never disagree.

## Page map

| Canvas board | Web address |
|---|---|
| Charlie-Baker-portfolio.dc.html | `/` (Home) |
| Charlie-Baker-about.dc.html | `/about/` |
| Charlie-Baker-work.dc.html | `/work/` |
| Charlie-Baker-clients.dc.html | `/clients/` |

Each page also has a `-mobile` board. The "Work library" canvas page holds every piece of work with an ID (PD-, DS-, MS-, UX-, BR-, X-).

## Content rules

- Charlie is positioned as a senior UX and product designer and design partner, with 13+ years of experience, based in the United Kingdom. He is not presented as Drewl's co-founder, and the site doesn't say "freelancer".
- Don't mention Drewl, Interface.House or his university anywhere on the site. Don't mention Spain.
- Show work as Charlie's own. Only name a client when the Drive index lists its Client_status as Known.
- Lead with video. Spread work across clients so no single project dominates.
- Image ratios: 16:9, 4:3 or 1:1 only. No look-alike images that make the site feel templated.
- Copy should show him actively doing the work: plain, confident, human. British spelling.
- Nav order: About me, Expertise, Clients, Work, then the Let's chat button.
- Pop-ups must fit their content.

## Things to know

- **The booking calendar only works on the live site.** Claude Design can't load Cal.com, so the canvas shows a mock calendar. `cal-embed.js` replaces it with the real one on the live site. Mobile shows dates, then times. Desktop shows them side by side.
- **Cal.com account:** the account and event are still named "Drewl" ("Introduction with Drewl"). The site hides this, but booking confirmations and emails show it. Rename them in Cal.com. The "Cal.com" logo under the calendar disappears once "Disable Cal.com branding" is switched on in Cal.com (may need a paid plan).
- **Mobile layout** lives in each page's `mob-fix`, `mob-fix2` and `bk-fix` style blocks (breakpoint 760px).
- **Still to do:** The Privacy policy link still points to `#`. 56 pieces of work have no confirmed client name yet.

## Change log

Newest first. Add a line for every change you publish.

- 2026-12-02: Social links: LinkedIn (linkedin.com/in/charlie-george-baker) and X (x.com/charliegbaker) icons now link to Charlie's profiles on every page, desktop and mobile, opening in a new tab.
- 2026-12-01: Added `_source`, `_tools/build.py`, README and DESIGN.md so the site can be rebuilt from this repo alone.
- 2026-12-01: Booking: real Cal.com calendar embedded in the Let's chat section and pop-up. Photo moved next to "Let's talk".
- 2026-12-01: YouTube links. HTTPS enforced.
- 2026-11-30: First launch on charliebaker.co.uk.
