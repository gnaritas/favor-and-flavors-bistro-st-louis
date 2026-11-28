# Deploy — favor-and-flavors-bistro-st-louis (t_32e8c23f, built 2026-11-28)

- Live origin: https://favor-and-flavors-bistro-st-louis-demo.up.railway.app (noindex demo host)
- Carrier: project the-plain-bar `604a72a9-09eb-4169-920d-e64619651640` (account-wide project cap — co-host pattern; NEVER project delete, teardown = serviceDelete on `7694b112` only)
- Service: favor-and-flavors-bistro-st-louis `7694b112-c5a1-4694-bb41-4c578930b0c1` — created via `railway api` GraphQL serviceCreate (projectId String), re-proved via project-scoped service sweep (30 hits 1)
- Deploys: first 534e8d53 (pre-var), final 047b1fb4 (BREVO var applied), latest status SUCCESS
- Domain: created `railway domain` id 2198e927-5feb-438d-b46f-39bb00309e3a, renamed with `railway domain update <id> --domain favor-and-flavors-bistro-st-louis-demo` (positional id required); canonical/og/sitemap pinned to -demo from first build (no re-pin needed)
- Secrets: BREVO_API_KEY via --stdin xkeysib-onward slice from ~/.hermes/secrets/brevo_smtp_key.txt; sha256[:16] cffe2fd403422f54 == working-sibling fingerprint (triple hash-match)
- Repo: github.com/gnaritas/favor-and-flavors-bistro-st-louis (public, no secrets), branch main
- Verified live (2026-11-28): 11-URL curl walk all 200/expected-404, content-types correct, <500 KB/page; live==local md5 identical for 11 assets; /open?t= 200 image/gif 43B; form drill POST /contact → 303 /thanks, railway logs `MAILSENT 201 <202611282134.38960901897@smtp-relay.mailin.fr>`
- Render sweep: DOM gates PASS both viewports (overflow 0, console errors 0, map iframes 1 on index/dinner/contact, 0 on story — story has no map); shots + sheets under shots/; vision adjudication: story 'map overlap' claim died (iframes:0 = phantom at downscale), desktop footer/CTA misalignment claims died under rect probes (132–1148 center, gaps 20/20/20), text-oddity leads (PRENOON/pattyed/SENSING/blog/delivery) absent from disk = misreads. RENDER-SWEEP PASS
- Pages (9): / /menu /breakfast-brunch-st-louis /dinner-comfort-plates-st-louis /story /contact /privacy /thanks + 404; style.css, og.png 1200×630, favicon.svg, sitemap.xml (7 locs), robots.txt
