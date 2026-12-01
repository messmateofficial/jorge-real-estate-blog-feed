# jorge-real-estate-blog-feed

Public RSS feeds (`feeds/en.xml`, `feeds/es.xml`) and optimized image assets (`assets/images/YYYY/MM/`) for the Jorge Lucena Realtor blog. Article pages under `articles/` are noindex and point their canonical URL to jorgelucenarealtor.com.

Only publication-ready articles and their public images belong here. Never commit credentials, customer data or internal documents.

## Rules
- One image per file, unique names: `<lang>-<date>-<slug>-<role>.jpg`. Never delete an image referenced by a published article.
- Feeds keep only the newest 30 items; permanent copies stay in `articles/` and `data/articles.json`.
- Recovery: rebuild any feed from `data/articles.json` and `articles/`. Repository stays well under the 1 GB Pages guideline (about 0.4 MB per article).
