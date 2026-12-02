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
- In every article the featured cover is the first image in the HTML, because Lofty uses the first image as the featured image.
