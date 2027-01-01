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
4. Change the icon letter in `favicon.svg`, and the name in `manifest.webmanifest`.

Only put figures on it that you can prove. Leave out an app you don't need by deleting it from the `home()` list in `index.html`.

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
