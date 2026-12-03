# PPIU · Time to Talk · Units 11–15 (Group 4)

Static website (single `index.html`) — vocabulary cards, grammar, quizzes, EN/ខ្មែរ toggle, dark/light theme.
No build step. Works on GitHub Pages as-is.

## Deploy to GitHub Pages
1. Create a new empty repo on GitHub (e.g. `ppiu-units-11-15`).
2. In this folder:
   ```
   git init
   git add .
   git commit -m "PPIU Units 11-15 site"
   git branch -M main
   git remote add origin https://github.com/<your-username>/ppiu-units-11-15.git
   git push -u origin main
   ```
3. GitHub → repo **Settings → Pages → Build and deployment**: Source = *Deploy from a branch*, Branch = `main`, Folder = `/ (root)` → Save.
4. After ~1 minute the site is live at `https://<your-username>.github.io/ppiu-units-11-15/`.

The QR code on the last slide automatically uses the live address on `*.github.io`.
For a custom domain, add a `CNAME` file and set `SITE` near the top of the `<script>` in `index.html` to that domain.
