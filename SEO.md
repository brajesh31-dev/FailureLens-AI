# Search identity and structured data

The public site uses an absolute HTTPS canonical under the repository subpath. The homepage identifies Brajesh Kumar and the aliases Brajesh, brajesh31 and brajesh31-dev in the footer. The application dashboard sets noindex because deployed research interfaces may contain local or private research context. Keep private records outside the static site and use real access controls on the API.

| File | Responsibility |
| --- | --- |
| [site/index.html](site/index.html) | Visible project identity, canonicals, Open Graph, X, linked schema.org graph |
| [site/guide.html](site/guide.html) | Setup and documentation navigation with separate title and canonical |
| [site/sitemap.xml](site/sitemap.xml) | The two public canonical pages |
| [site/robots.txt](site/robots.txt) | Diagnostic project-level crawler directives |
| [site/humans.txt](site/humans.txt) | Public maintainer identity |
| [web/app/layout.tsx](web/app/layout.tsx) | Dashboard metadata and visible links |
| [scripts/site.py](scripts/site.py) | Artifact and live HTML validation |

The entity graph uses stable identifiers for Person, WebSite, WebPage, SoftwareApplication and SoftwareSourceCode. Static share cards use an HTTPS PNG. Verify image content and canonical routing after deployment. Crawl policy normally comes from the host-root robots file. The project's sitemap still provides discovery for these URLs.

Check `python scripts/site.py` locally and `python scripts/site.py --live` after deployment. Verify repository topics and homepage by reading the live repository metadata. Search placement and indexing remain external outcomes. [Deployment](DEPLOYMENT.md)
