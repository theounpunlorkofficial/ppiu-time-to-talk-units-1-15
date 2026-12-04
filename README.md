**PPIU · Time to Talk · Units 1–15 (Group 4)**  
Static website (single `index.html`) — vocabulary cards, grammar, quizzes, EN/ខ្មែរ toggle, dark/light theme.  
   
 No build step. Works on GitHub Pages as-is.  
**Deploy to GitHub Pages**  
1. Create a new empty repo on GitHub (e.g. `ppiu-time-to-talk-units-1-15`).  
2. In this folder:  
3.   
```  
git init  
 git add .  
 git commit -m "PPIU Time to Talk Units 1-15 site"  
 git branch -M main  
 git remote add origin https://github.com/<your-username>/ppiu-time-to-talk-units-1-15.git  
 git push -u origin main  
   
```  
4. GitHub → repo **Settings → Pages → Build and deployment**: Source = *Deploy from a branch*, Branch = `main`, Folder = `/ (root)` → Save.  
5. After \~1 minute the site is live at `https://<your-username>.github.io/ppiu-time-to-talk-units-1-15/`.  
The QR code on the last slide automatically uses the live address on `*.github.io`.  
   
 For a custom domain, add a `CNAME` file and set `SITE` near the top of the `<script>` in `index.html` to that domain.  
**Presentation controls (updated)**  
- **F**: Toggle fullscreen presentation mode  
- **O**: Open slide overview and jump to any section  
- **N**: Toggle presenter notes  
- **P**: Toggle the on-screen laser pointer  
- **Space / → / Page Down**: Next slide  
- **← / Page Up**: Previous slide  
- **Esc**: Close overlays and turn off the pointer  
The presentation also includes Classroom Quiz Mode, which lets the presenter reveal the correct answer after the audience has selected an option. The original lesson content, vocabulary, grammar, examples, group details, language toggle, theme toggle, and GitHub Pages structure are retained.

## Recent interface improvements
- The opening “Time to Talk” cover now follows the selected light/dark theme.
- On mobile screens, the unit navigation includes visible left/right arrows so users can discover and scroll to all Units 1–15.
- The selected unit scrolls into view automatically on smaller screens.

## Bug-fix update
- Fixed: Khmer closing slide said Units 11–15 (now 1–15); grammar "Note:" sentences are now translated in Khmer; Unit 14 example notes were swapped.
- Fixed: vocabulary card text no longer clipped; mobile header is compact and scrolls away instead of covering ~30% of the screen.
- Fixed: Space no longer hijacks focused buttons; Ctrl/Cmd/Alt shortcuts (Ctrl+F, Ctrl+P, Alt+←/→) work normally; arrows/Space ignored while a popup is open; Esc closes Vocabulary Practice.
- Fixed: browser Back/Forward and editing the `#unit-N-…` hash now change slides.
- Fixed: Classroom quiz keeps the selected answer and score when you leave and return or toggle the mode.
- Fixed: panels keep `aria-hidden` in sync when opened and closed.
