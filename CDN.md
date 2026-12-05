# Versioned public assets

Use the exact GitHub release tag when consuming a public asset. For the latest prototype patch the expected version prefix is:

```text
https://cdn.jsdelivr.net/gh/brajesh31-dev/FailureLens-AI@v0.1.1/
```

| File | Expected MIME type | Use |
| --- | --- | --- |
| `site/logo.svg` | `image/svg+xml` | Product mark |
| `site/banner.svg` | `image/svg+xml` | Documentation banner |
| `site/social.png` | `image/png` | Social card |
| `site/styles.css` | `text/css` | Public presentation stylesheet |

See [CDN delivery](docs/cdn.md) for verification, caching, fallback and integrity. The public site itself uses repository-relative assets so the deployment does not depend on the CDN.
