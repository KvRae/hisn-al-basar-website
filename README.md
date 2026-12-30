# Hisn Al-Basar website

The website of Hisn Al-Basar (حصن البصر), an Android app that covers inappropriate images, blurs pictures of people and
blocks inappropriate sites. It has the home page, the privacy policy, help, and credits, in Arabic and English.

It is plain HTML and CSS: no framework, no build step, no scripts, no cookies, and nothing from other sites.
All the movement is CSS that follows the scrolling, in `site/assets/motion.css`. Browsers without it, and people who
asked for less motion, get the same pages standing still.

## Layout

```text
site/                    What goes online, exactly as it is here
  index.html             Home, in Arabic. English is in en/
  privacy/ help/ credits/
  404.html               The only page with addresses that start with /hisn-al-basar-website/
  assets/                Style, fonts with their licences, pictures
tools/desert.py          Draws the day in the desert behind the gate; motion.css moves it
tools/patterns.py        Draws the tiles, battlements and pictures of the sections
tools/windows.py         Draws the windows of "Who is it for?": the people, the frame, the shutters
tools/stairs.py          Draws the door and the heart on the stairs of "It starts with one look"
tools/route.py           Draws the road and the four gates of "How it works"
tools/letters.py         Draws the calligraphy: titles, logo, the name in the header
tools/check.py           Checks links, languages and the rules above
.github/workflows/       Checks every change, and puts main online
```

## Look at it

Serve it under the same path as online, or the 404 page can't find its style:

```sh
mkdir -p /tmp/www && ln -sfn "$PWD/site" /tmp/www/hisn-al-basar-website
python3 -m http.server 8000 --bind 127.0.0.1 --directory /tmp/www
```

Then open <http://localhost:8000/hisn-al-basar-website/>.

## Change it

- Every page exists twice, in Arabic and English. Change both.
- The header and footer are repeated in every page.
- Run `python3 tools/check.py` before you commit. The workflow also runs the HTML checker of the W3C.
- **A title or the name changed?** Change the words in `<span class="said">`, then run `tools/letters.py`, which draws
  them again. The two fonts it needs are named at its top.
- **Never retype or change the verses** on the home pages. They are copied byte for byte from the app.
- Use gentle words: a child may read this.

### When a version is out

The app's repository is private, so visitors can't open its releases. The install file of the direct version is
therefore published as a release of **this** repository, which is public. The site links to
<https://github.com/KvRae/hisn-al-basar-website/releases/latest/download/Hisn-Al-Basar.apk>, which always is the file of the newest release that isn't a draft or a "pre-release". So the file must always
have that name.

Nothing has to be changed here for a release. Until the first one, both home pages say that the app comes soon. Each
deployment runs `tools/release.py`, which asks GitHub whether there is a release and puts the button on the pages, and
`release.yml` starts a deployment whenever a release is published or taken away. `python3 tools/release.py --test` shows
the pages with the button; undo it with `git restore site`.

For AppGallery and Google Play, look for `DOWNLOADS` in `site/index.html` **and** `site/en/index.html` once that store
shows the app. Delete the `<span class="soon">…</span>` on its card, take the link below it out of its comment, and put the
address in place of `APPGALLERY_LINK` or `GOOGLE_PLAY_LINK`. `python3 tools/check.py` fails if the two pages differ.

The logos of Google Play, AppGallery and GitHub are on the cards already, at the owner's wish, on signs that `tools/patterns.py` draws from `tools/logos/`, above "Coming soon" and without a
link. Google's rules prefer its badge, and allow that only for an app that is on Google Play. So once the app is out,
download the official badge in Arabic and English into `site/assets/img/` and put it inside the link in place of the words,
with the words as its `alt`. Huawei makes its badge in AppGallery Connect ("Badge links"). Leave shapes and colours as they are.
The GitHub card leads to the install file, never to the code.

### When the app changes

The privacy policy describes what the code does. If the app gets a new permission, stores something new or sends
anything, change `site/privacy/` and `site/en/privacy/`, and their date, before the new version is published.

## Put it online

In the repository's settings, under Pages, choose "GitHub Actions" as the source. After that, every push to `main` is
checked and then deployed.

The site is at **<https://kvrae.tech/hisn-al-basar-website/>**. It needs no domain setting of its own: the domain belongs to the
owner's main GitHub Pages site, and GitHub serves the other sites of the same owner in folders of it. The addresses at
`github.io` only lead there. Two things to look after:

- **Turn on "Enforce HTTPS"** under Pages in the repository of the main site, the one with the domain. Until then the
  pages also open without encryption, and `github.io` sends people to that version.
- The app and the store answers link to the privacy policy at this address. If the domain is given up or moved,
  they have to change too.

The address is written in the head of each page, `sitemap.xml`, `robots.txt` and `tools/check.py`. To move the site,
replace it everywhere:

```sh
grep -rlF 'https://kvrae.tech/hisn-al-basar-website/' site tools | xargs sed -i 's|https://kvrae.tech/hisn-al-basar-website/|https://NEW.ADDRESS/|g'
```

`404.html` also has `/hisn-al-basar-website/` in its links. Search engines read `robots.txt` only at the top of a domain, so ours
has no effect as long as the site is in a folder. `sitemap.xml` can be given to them directly.

## Licences

No licence has been chosen for this website yet. The fonts Readex Pro and Amiri Quran are under the SIL Open Font
License 1.1; the texts are beside them in `site/assets/fonts/`.
