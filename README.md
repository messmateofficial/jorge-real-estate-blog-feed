# jorge-real-estate-blog-feed

Public RSS feeds (`feeds/en.xml`, `feeds/es.xml`) and optimized image assets (`assets/images/YYYY/MM/`) for the Jorge Lucena Realtor blog. Article pages under `articles/` are noindex and point their canonical URL to jorgelucenarealtor.com.

Only publication-ready articles and their public images belong here. Never commit credentials, customer data or internal documents.

## Rules
- One image per file, unique names: `<lang>-<date>-<slug>-<role>.jpg`. Never delete an image referenced by a published article.
- Feeds keep only the newest 30 items; permanent copies stay in `articles/` and `data/articles.json`.
- Recovery: rebuild any feed from `data/articles.json` and `articles/`. Repository stays well under the 1 GB Pages guideline (about 0.4 MB per article).

## Hosting
- GitHub is the source repository. The public host is recorded in `data/base_url.txt`.
- To move to a new host after its first deployment succeeds: `python3 tools/set_base_url.py https://NEW-HOST` and commit. Article IDs (`guid`) never change.
- `_headers` (read by Cloudflare) keeps the host itself out of search results; articles are meant to rank on jorgelucenarealtor.com only.
- TESTED 2026-12-02: Lofty ignores `<enclosure>` and `<media:content>`. Its featured image is the FIRST image in the article HTML. Put the cover first in `content:encoded`, and keep both Lofty feeds on "Remove featured image from post content: Yes" so the cover shows once.
- Images in the article HTML carry no `width`/`height` attributes (Lofty stretches them); use `style="max-width:100%;height:auto;display:block;"`.
- Lofty remembers every guid it has imported (even after the post is trashed) and never re-imports or updates it. Fix an imported article in the Lofty editor.
- Lofty imports when a feed is switched On (immediately), at its daily 7:00 AM sync, or when the sync icon beside "Imported Items" is clicked. Re-saving feed settings does not sync.
