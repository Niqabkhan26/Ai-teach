# AI Teach

Multilingual website for the AI Teach online academy in Peshawar. Built with Next.js App Router, TypeScript, Tailwind CSS and lightweight JSON dictionaries; no runtime i18n library is required.

## Requirements

- Node.js 20 or newer
- npm
- A Resend account and a verified sender domain to deliver enrollment messages

## Run locally

```bash
npm install
Copy-Item .env.example .env.local
npm run dev
```

Open [http://localhost:3000/en](http://localhost:3000/en). `/` redirects to English; selecting Urdu or Pashto saves the preference in a first-party cookie and takes the visitor to the matching localized route.

## Run as a Streamlit app

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL shown by Streamlit, normally `http://localhost:8501`.

## Production checks

```bash
npm run lint
npm run build
npm start
```

The localized pages are statically generated. The enrollment endpoint is a Node.js server route.

## Environment variables

| Variable | Required | Purpose |
|---|---:|---|
| `RESEND_API_KEY` | For form delivery | Resend API key. Keep it server-side; never expose it with a `NEXT_PUBLIC_` prefix. |
| `RESEND_FROM_EMAIL` | For form delivery | Sender address on a domain verified with Resend, e.g. `AI Teach <enroll@your-domain.example>`. |
| `NEXT_PUBLIC_SITE_URL` | Before deployment | Public canonical origin, e.g. `https://your-domain.example`. Used for canonical links, sitemap and robots. |

The API returns an explicit service-unavailable response until both Resend variables are configured. Configure the sender domain and DNS in Resend before accepting email enquiries. If email delivery is unavailable, the form offers a WhatsApp handoff with the entered enquiry details prefilled; the visitor still reviews and sends that message in WhatsApp.

## Localization

- Routes are `/en`, `/ur`, and `/ps`; page slugs stay consistent across languages.
- UI strings live in `messages/en.json`, `messages/ur.json`, and `messages/ps.json`.
- Language metadata and direction are set on the root HTML element. Urdu and Pashto use RTL layout and Noto Nastaliq Urdu / Noto Naskh Arabic with local system fallbacks.
- Course price, timings, platform, batch date, seats, certificate status, and the localized eight-week outline live in `lib/course-data.ts`.
- Update all three JSON dictionaries together when adding a UI string. Add the new route metadata in the `meta.titles` and `meta.descriptions` objects, and add its page route to `app/sitemap.ts`.
- Run `npm run translation-review` to regenerate the complete key-and-string review ledger. Urdu and Pashto content must be reviewed by native speakers before launch.

## Enrollment and rate limiting

`POST /api/enroll` validates and sanitizes every field server-side, applies a honeypot and a per-instance IP rate limit (5 attempts per 10 minutes), then sends an email through Resend. The client also uses native required/type validation. The in-memory limit is intentionally dependency-free but is best-effort on serverless platforms because instances do not share memory; use a shared rate-limit store at scale.

## Deployment

### Vercel

1. Import the project into Vercel and use the standard Next.js preset.
2. Set `RESEND_API_KEY`, `RESEND_FROM_EMAIL`, and `NEXT_PUBLIC_SITE_URL` in the project environment settings for each environment.
3. Add the deployed domain to Resend and verify its DNS records.
4. Deploy and verify `/en`, `/ur`, `/ps`, `/sitemap.xml`, `/robots.txt`, and a test enrollment submission.

### Netlify

1. Import the repository; Netlify's Next.js runtime/plugin should detect the App Router application.
2. Set the same environment variables in Site configuration.
3. Confirm the deployment uses a supported Node.js runtime and that route handlers are enabled by the Next.js adapter.
4. Deploy and verify all localized routes and the enrollment endpoint as above.

## Before launch

- Confirm class days/time in PKT, next batch date, platform, recording availability, seat count, and certificate status in `lib/course-data.ts`.
- Replace `[ACCOUNT DETAILS]` in the localized payment content only after confirming JazzCash, Easypaisa and bank transfer instructions.
- Add approved logo and real student work/testimonials only with permission. Do not invent counts or outcomes.
- Configure the live domain, Resend sender/DNS and keys; review privacy, terms and refund drafts with the academy.
- Complete native-speaker review in `TRANSLATION_REVIEW.md`.
- Test responsive layouts at 360px, 768px and 1280px, plus keyboard navigation, contrast, screen-reader labels and mobile network performance.

## Design and accessibility

Palette tokens are defined in `app/globals.css` and `tailwind.config.ts`. Layouts use logical CSS properties for RTL, keyboard focus rings, semantic headings, a skip link, reduced-motion support, system fallbacks and no video or image-heavy hero.
