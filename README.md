# brads-site

Sends every brads.io address to its page on [gyra.io](https://gyra.io). brads was the studio's old name; gyra replaced it
on 2026-11-12. Plain static HTML, built by one Python script, served free by GitHub Pages from `main` `/docs`.

| brads.io | goes to |
|---|---|
| `/`, `/stitchwell/` | `https://gyra.io/stitchwell/` |
| `/privacy/stitchwell/` | `https://gyra.io/stitchwell/privacy/` |
| `/privacy/` | `https://gyra.io/privacy/` |
| `/support/` | `https://gyra.io/support/` |
| `/terms/` | `https://gyra.io/terms/` |
| anything else (404) | `https://gyra.io/` |

GitHub Pages cannot send a 301, so each page is an instant meta refresh plus `rel=canonical` and a plain link.

## Edit and rebuild

1. Change `REDIRECTS` at the top of `build.py`.
2. Run `python3 build.py`. This rewrites `docs/`, including `docs/CNAME`; keep that file, or the domain disconnects.
3. Commit and push. GitHub Pages republishes in about a minute.

Do not use brads.io addresses in App Store Connect or in an app. New pages belong in the gyra.io site.

## One-time setup (owner)

### 1. Publish on GitHub Pages
1. Create a **public** GitHub repo `brads-site` and push this folder (`gh repo create brads-site --public --source . --push`).
2. On GitHub: repo › Settings › Pages › Build and deployment › Source **Deploy from a branch** › Branch `main`, folder `/docs` › Save.
3. In the same page, Custom domain should show `brads.io` (it comes from `docs/CNAME`).

### 2. Point brads.io at GitHub (WordPress.com › Upgrades › Domains › brads.io)
**First, name servers.** The domain is registered at WordPress.com but (as of 2026-11-11) its name servers are still `ns1/ns2.sedoparking.com`, so it shows a parking page and any DNS records added at WordPress.com are ignored. In **Name servers**, switch to **Use WordPress.com name servers** (`ns1.wordpress.com`, `ns2.wordpress.com`, `ns3.wordpress.com`). If the domain is listed for sale or parked in a Sedo account, remove it there too.

Then, in **DNS records**: Remove any existing **A**/**AAAA** records for the root (`@`) and any `www` record that points to WordPress, then add:

| Type | Name | Value |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| AAAA | @ | 2606:50c0:8000::153 |
| AAAA | @ | 2606:50c0:8001::153 |
| AAAA | @ | 2606:50c0:8002::153 |
| AAAA | @ | 2606:50c0:8003::153 |
| CNAME | www | `kylerezza.github.io` |

If WordPress.com won't let you edit root records, the domain is probably still connected to a WordPress.com site; disconnect it from that site first (verify in WordPress.com's domain settings).

### 3. Turn on HTTPS
After DNS has spread (minutes to a few hours), go back to GitHub › Settings › Pages, wait for the domain check to pass, and tick **Enforce HTTPS**.

### 4. Check it
`dig +short NS brads.io` shows `wordpress.com` servers, `dig +short brads.io` shows the four `185.199.x.153` addresses, and
`https://brads.io/privacy/stitchwell/` lands on `https://gyra.io/stitchwell/privacy/`.
