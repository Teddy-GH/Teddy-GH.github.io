# Tewodros (Teddy) Girma portfolio

A responsive portfolio web app. Visitors read it; the owner signs in to add, edit, reorder and delete projects, roles, skill groups and principles. It installs as a Progressive Web App and works offline.

## Files
- `index.html` — the app: styles, rendering and the editor; content is also prerendered so the page reads without JavaScript
- `content.json` — starter content (projects, roles, skills, principles, and the extras boxes: education, recognition, certifications, languages)
- `config.js` — your Supabase URL and anon key (empty means read-only from `content.json`)
- `supabase/schema.sql`, `supabase/seed.sql` — database table, access rules and starter rows
- `prerender.js` — refreshes the no-JavaScript copy inside `index.html` from `content.json`
- `cv.html` — one-page CV, prints cleanly to PDF
- `manifest.webmanifest` — app name, colours and icons for installing
- `sw.js` — service worker: caches the site for offline use
- `icons/` — app icons (192, 512, maskable 512, Apple touch) and `og.png` for link previews

## Editing on the live site
1. Create a free project at supabase.com (your account).
2. In its SQL editor, run `supabase/schema.sql`. It already allows only teddygirma20@gmail.com to change content; everyone can read it.
3. Authentication > Sign In / Providers: keep Email on and turn off "Allow new users to sign up". Then Authentication > Users > Add user with your email, and add your site's address under URL Configuration > Redirect URLs.
4. Project Settings > API: copy the project URL and the anon public key into `config.js`. The anon key is meant to be public; the access rules protect your data.
5. On the site, press "Owner sign-in" in the footer, open the emailed link, then press "Edit site". If the database is empty, press "Copy starter content in" once (or run `supabase/seed.sql`).

Editable sections: Selected work (projects), How I work (principles), Experience (roles), What I bring (skill groups) and the boxes under it (education, recognition, certifications, languages, or any new box you add). The hero and contact text are fixed in `index.html`.

In edit mode every item has Edit, Move up, Move down and Delete; each section has an Add button. A delete can be undone from the message that appears for a few seconds.
Dates for roles are written one period per line, like `2020-08 to 2025-07` or `2026-05 to now`.

Inside the claude.ai preview, the same editor saves to the artifact's own storage, and only the owner sees "Edit site".

## Changing the starter content by hand
Edit `content.json`, then run `node prerender.js index.html content.json` so the no-JavaScript copy matches. After changing files, bump `VERSION` in `sw.js` so returning visitors get the new version.

## Run locally
    python3 -m http.server 8080
Open http://localhost:8080. Service workers run on localhost and on HTTPS only.

## Put it on GitHub Pages (free), at https://teddy-gh.github.io/
1. Sign in to GitHub as Teddy-GH and create a new repository named exactly `Teddy-GH.github.io`. It must be Public for free Pages.
2. On the empty repository page, choose "uploading an existing file", then drag in everything from this folder (unzip `portfolio-site.zip` first), including the `icons` folder. Commit to `main`.
3. Settings > Pages > Build and deployment: Source "Deploy from a branch", branch `main`, folder `/ (root)`. Save.
4. After a minute or two the site is live at https://teddy-gh.github.io/. Open it on your phone and use "Install app" or "Add to Home Screen".
5. Check it with Lighthouse in Chrome DevTools, and paste the address into LinkedIn's Post Inspector to see the link preview.

If you use another repository name, the address becomes https://teddy-gh.github.io/REPO-NAME/; then change the `og:image`, `og:url`, canonical and JSON-LD `url` in `index.html`, and the addresses in `robots.txt` and `sitemap.xml`.

Without Supabase settings in `config.js`, the public site is read-only and shows `content.json`. To change content then, edit `content.json`, run `node prerender.js index.html content.json`, bump `VERSION` in `sw.js`, and upload the changed files. To edit on the live site instead, follow "Editing on the live site" above.

## Checks before going public
- Lighthouse in Chrome DevTools: PWA installable, offline, performance and accessibility.
- Contact links (LinkedIn, email, GitHub) are in the hero, the contact section and `cv.html`.
- `cv.html` is static; update it by hand when your roles change.
- After deploying, run the prerender once more so search engines and link previews see your latest content.

## Projects page
`projects.html` shows every case study in detail (read from the same database as the home page, or `content.json`) and a chosen set of GitHub repositories. The list and its order are the `KEEP` list in `projects.html`; `repos.json` holds their details so the page never depends on GitHub's rate limit, and GitHub's API refreshes dates and descriptions when it answers. After changing `KEEP`, run `python3 update-repos.py` (needs the GitHub CLI) to rebuild `repos.json`. To change the no-JavaScript copy of the case studies, run `node prerender-projects.js projects.html content.json`.
