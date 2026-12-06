# PPIU · Time to Talk · Units 1–15 (Group 4)

Static website — vocabulary cards, grammar, quizzes, EN/ខ្មែរ toggle, dark/light theme, presenter tools.
No build step. Works on GitHub Pages as-is.

## Files (upload ALL of them to the repo root)
| File | Purpose |
|---|---|
| `index.html` | the whole website |
| `qrcode.min.js` | QR-code library (qrcodejs 1.0.0, MIT). Hosted in this repo so the site no longer loads scripts from a CDN |
| `qrcode.LICENSE.txt` | licence for the QR library |
| `tools/update-csp-hash.py` | maintenance tool (see "Editing the site") |
| `README.md` | this file |

## Deploy to GitHub Pages
1. Open your repository on GitHub → **Add file → Upload files**, upload every file above (keep the `tools` folder), commit to `main`.
2. **Settings → Pages**: Source = *Deploy from a branch*, Branch = `main`, Folder = `/ (root)`.
3. After about a minute the site is live at `https://<username>.github.io/ppiu-time-to-talk-units-1-15/`.
   If `qrcode.min.js` is missing, the QR code shows a fallback message instead of the QR.
For a custom domain, add a `CNAME` file and set `SITE` near the top of the `<script>` in `index.html`.

## Editing the site (IMPORTANT)
The Content Security Policy contains a SHA-256 hash of the inline `<script>` in `index.html`.
**After any edit to that script — even one space — run:**
```
python3 tools/update-csp-hash.py
```
Otherwise browsers block the script and the page is empty. Edits to the HTML/CSS outside the `<script>` do not need this.

## Presentation controls
- **F** fullscreen presentation mode · **O** slide overview · **N** presenter notes · **P** laser pointer
- **Space / → / Page Down** next slide · **← / Page Up** previous slide · **Esc** close overlays
- Browser shortcuts (Ctrl+F, Ctrl+P, Alt+←/→ …) are left alone. Classroom Quiz Mode lets the presenter reveal answers after the audience votes.

## Security
- Content Security Policy (meta tag): scripts only from this site + the hashed inline script (no `unsafe-inline` for scripts, no third-party script hosts); fonts only from Google Fonts; no frames, objects or form posts; `strict-origin-when-cross-origin` referrer policy.
- HTML escaping helper encodes `& < > " '`; no `eval`, no inline event handlers; the QR library is self-hosted (npm `qrcodejs@1.0.0`, tarball checksum verified against the npm registry).
- Limits of GitHub Pages: HTTP headers such as `frame-ancestors` / `X-Frame-Options` cannot be set, so clickjacking cannot be fully blocked. Google Fonts is still loaded from Google. Protect the GitHub account with 2FA and review collaborators/branch protection.
- This is a source-level hardening pass, not a penetration test.

## Change log
**v4** – security build merged with all fixes below; QR library self-hosted (no CDN, no SRI gap); `<noscript>` message (EN/ខ្មែរ) when JavaScript is off; `tools/update-csp-hash.py`.
**v3** – Khmer mode translates cover page, Vocabulary Practice popup, Slide Overview and Presenter Notes; popups trap Tab focus and return it on close; darker gold for readable contrast in light theme; theme button uses an SVG icon; equal header-button heights; accessible names for unit buttons and flip-card state; Open Graph link-preview tags.
**v2** – Khmer closing slide says Units 1–15; grammar "Note:" sentences translated to Khmer; Unit 14 example notes un-swapped; vocabulary cards size to their text (no clipped text); compact mobile header; Space no longer hijacks focused buttons and Ctrl/Cmd/Alt shortcuts work; arrows/Space ignored while a popup is open and Esc closes Vocabulary Practice; Back/Forward and `#unit-N-…` hash links change slides; Classroom quiz keeps answer and score; `aria-hidden` kept in sync.
