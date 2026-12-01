# Working on charliebaker.co.uk (guide for Claude)

Read this, plus README.md (where everything lives) and DESIGN.md (the look), before doing anything on Charlie's portfolio site. Charlie isn't technical. Do the work end to end, check it, and report the outcome in plain words. Don't hand him steps he could avoid.

## The pipeline

Claude Design canvas → `_source/pages` in the GitHub repo → `python3 _tools/build.py` → push to `main` → GitHub Pages publishes https://charliebaker.co.uk

- **Canvas:** the Claude Design artifact "Design", slug `150df855-92e5-433c-b45a-c2209fb9ab97`, shared publicly. The live boards are on the "Site" page: `project/Charlie-Baker-{portfolio,about,work,clients}.dc.html`, each with a `-mobile` board.
  - Read files with the artifact tools (`list_files`, `read_file`).
  - Publish with `publish_files`, using mode "patch", `shared_live: "public"`, `artifact_title: "Design"`, and the current `base_version`.
  - Before publishing, compare the sha256 from `list_files` with your copy so you never overwrite Charlie's edits.
  - Re-read `project/canvas.json` before any layout change.
- **Repo:** `charliedrewl/charliebaker.co.uk`, public. On Charlie's Mac it's at `~/Sites/charliebaker.co.uk`.
  - Use the Desktop Commander tools on his Mac for git, `gh` (signed in as charliedrewl) and python3. Keep each command under about 2 minutes.
  - The connected folder is that repo. To get a file built in the cloud onto the Mac, send it, commit it into `.libtmp/` inside the repo, then move it into place with Desktop Commander and delete `.libtmp`.
- **Build:** `python3 _tools/build.py` must end with "All good". `python3 _tools/make_mobile.py` refreshes the mobile boards from the desktop pages.
- **Publish check:** after pushing, wait for `gh api repos/charliedrewl/charliebaker.co.uk/pages/builds/latest --jq .status` to say `built`, then check the live URL.

## Rules Charlie has set

- **Explorations go on new boards with options, next to the original.** Never edit an approved board in place to try something out. Once he picks a direction, make the change on the real board.
- **Old work goes on an Archive page, try-outs on an Explorations page.** Keep the Site page to live boards only.
- **Every change reaches both desktop and mobile.** Check every page at 1440, 1024 and 390 with no console errors before publishing. The logic eval error "[dc-runtime] logic class eval FAILED" means a page script broke.
- **Content rules** are in README.md (positioning, no Drewl / Interface.House / university / Spain, 16:9 / 4:3 / 1:1 media only, videos first, spread work across clients, nav order).
- **Pop-ups must fit their content.**
- **British spelling.** Plain, confident copy.
- **Log every published change** in README.md's change log.

## Gotchas

- **Booking calendar:** it's real only on the live site (`cal-embed.js`, Cal.com link `charlie-baker/intro`). On desktop it is kept at 780px inside, scaled to fit, with Cal's side padding cropped. Don't hide Cal.com's own branding with CSS. That's a Cal.com account setting.
- **Mobile styles** live in each page's `<style id="mob-fix">`, `mob-fix2` and `bk-fix` blocks (max-width 760px). The hero needs `#hero-light.ab-top … !important` to override.
- **Work page filter script** is guarded by the marker `// mobile filter bar`. Never insert it twice.
- **Images uploaded to the canvas** appear as `/_blob/<id>`. `build.py` lists any new ones: download each into `assets/img` and add it to `BLOBS` in build.py.
- **Work library:** Google Drive "Charlie Baker – Portfolio library", charlie@drewl.com, synced on the Mac at `~/Library/CloudStorage/GoogleDrive-charlie@drewl.com/My Drive/Charlie Baker – Portfolio library`. Its "00 – Index.csv" lists every piece, with Client_status Known or TBC. Only name Known clients. CVs and profiles go in "08 – CV & profiles".
- **Not a design system yet.** Values are written into each page (see DESIGN.md). If Charlie agrees, the next step is tokens, components and a Foundations board, following the design-canvas-system skill.
