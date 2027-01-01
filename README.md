# Phone portfolio template

A portfolio that opens as a phone home screen: each app on the phone is a part of your work (posts, reels, campaigns, results, a case study, your experience). On a laptop the phone sits beside a short intro that changes with the app that is open. It has a light and a dark mode, glass icons and spring animations, and it works on a phone too.

It is one file, `index.html`, with no build step and nothing to install.

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https%3A%2F%2Fgithub.com%2Fetemis%2Fphone-portfolio-template)

## Make it yours

1. Click **Use this template** at the top of this page to copy it into your own GitHub account.
2. Open `index.html` and search for these placeholders. Replace each one with your own details:
   - `Your Name`, `Your role`, `you@example.com`
   - `your-profile` (LinkedIn), `your-username` (GitHub), `your-account` (TikTok)
   - `POST_CODE_1` and so on: the code in each Instagram post's link, the part after `/p/` or `/reel/`
   - `+00%`, `00,000`, `0.0%` and `DD Mon YYYY`: your own figures and dates
3. Put your pictures in the `work` folder with the same names as the placeholders: `post-1.jpg` to `post-8.jpg` (4:5), `reel-1.jpg` to `reel-4.jpg` (9:16), `portrait-square.jpg`, `portrait-wide.jpg`, `podcast-cover.jpg` and `ai-sample.jpg`.
4. Change the icon letter in `favicon.svg`, the icon pictures (`icon-192.png`, `icon-512.png`, `apple-touch-icon.png`, `favicon-32.png`) and the name in `manifest.webmanifest`.

Only put figures on it that you can prove. Leave out an app you don't need by deleting its line from the `home()` list in `index.html`.

## Change the colour and wallpaper

Run the small script that comes with it (it needs Python 3 and Pillow: `python3 -m pip install pillow`, or `py -m pip install pillow` on Windows):

```
python3 customise.py --accent "#2F5D8A" --wallpaper my-photo.jpg
```

On Windows, type `py` in place of `python3`.

- `--accent` moves every red and pink on the site to your colour, in light and dark mode, and in the tab icon. Run it on the original file; to try another colour, start again from a fresh copy of `index.html`.
- `--wallpaper` crops your photo to fit the phone (best portrait, at least 1300 × 2800 pixels) and saves it as `work/wp-photo.jpg`. The glass on the icons is drawn from it by itself. Add `--wallpaper-dark my-night-photo.jpg` for dark mode, or it uses a darker copy of the same photo.

You can use either one on its own.

## Add an app

The home screen has room for 16 apps, so put a new one in place of one you don't use. For an app called Awards:

1. In `const ICON = {`, add an icon. Draw the shape with `fill="url(#wg)"` and the details with `style="fill:var(--acc)"`, so it takes on the glass look:
   ```
   awards:'<svg viewBox="0 0 40 40"><circle cx="20" cy="16" r="10" fill="url(#wg)"/><path d="M14 24l-3 10 9-4 9 4-3-10z" style="fill:var(--acc)"/></svg>',
   ```
2. Next to the other app functions (for example just above `function writing(){`), add what the app shows:
   ```
   function awards(){
     return bar('Awards')+`<div class="pad"><p class="lead">Awards and mentions, newest first.</p><ul class="facts"><li><span>Award name</span><span>YYYY</span></li></ul></div>`;
   }
   ```
3. Add `awards` to the end of `const VIEWS = {...}`, and `awards:'Awards'` to the end of `const TITLES = {...}`.
4. In `home()`, change one app's line to `<li>${app('awards','Awards')}</li>`.
5. Optional: add `awards:[...]` to `const SIDE` for the text beside the phone on a laptop, and `awards:['Button label','#cv']` to `const CTX` for its button.

Open `index.html` in your browser and tap the new icon to check it. Copy the layouts of the other apps (cards, lists, figures) to fill it.

## Your copy is yours

**Use this template** makes a separate copy in your account. You can change it however you like, and nothing you change reaches the template or anyone else's copy. It works the other way too: later updates to this template don't reach copies that were already made, so to get them, copy the parts you want by hand.

### Where the content lives in index.html

| What | Look for |
|---|---|
| Posts and reels | `const POSTS` and `const REELS` |
| Campaigns | `const CAMPAIGNS` |
| Results | `function results` |
| Experience | `function cv` |
| Case study and the sign-up you can tap through | `function cs`, `const GROUPS`, `function proto` |
| Certificates, skills, education | `const CERTS`, `const SKILLS`, `function edu` |
| Other apps | `function b2b`, `function ai`, `function podcast`, `function writing` |
| The text beside the phone on a laptop | `const SIDE` |
| The About card | `sheetHTML` |

## Put it online

Click **Deploy with Vercel** above, or import your copy at vercel.com. Every change you push to GitHub then goes live by itself. Any static host works, since it is plain HTML.

## Search engines

The site tells search engines not to list it (the `robots` line in `index.html` and `vercel.json`), so only people you send the link to find it. To let Google list it, delete the `<meta name="robots" ...>` line and `vercel.json`.

## Credits

- Wallpaper: "Soft leaf shadows cast on a smooth beige plaster wall" by Pawel Czerwinski, [Unsplash](https://unsplash.com/photos/leaf-shadows-on-beige-wall-GES3XxdSWEg), Unsplash License.
- Fonts: Inter and Pinyon Script, SIL Open Font License.
- Animations: [Motion](https://motion.dev), MIT licence.

The template's own code is under the MIT licence in `LICENSE`. The photo, fonts and Motion keep their own licences above.
