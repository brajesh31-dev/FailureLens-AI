# jsDelivr delivery and verification

Public, authorized graphics and stylesheet bytes can be served from the source tag. GitHub Pages uses local copies. The CDN supplies static bytes and supports no application execution.

```html
<img
  src="https://cdn.jsdelivr.net/gh/brajesh31-dev/FailureLens-AI@v0.1.1/site/logo.svg"
  alt="FailureLens AI"
  width="96"
  height="96">
```

Exact tags make deployments reproducible and are suitable for caching. Use a new tag to publish corrected bytes. Commit- or tag-pinned delivery still merits verification when an asset is first published. Fetch the published tag and run `python scripts/cdn.py v0.1.1`. It checks response MIME types and exact Git blob bytes. Checkout line endings do not affect the comparison. Review the release package SHA-256 sums separately.

If an address returns 404, check repository visibility, exact tag, path case and public availability. When bytes are stale or propagation delays interrupt a check, retry against the exact version and compare the tag before changing the consumer. Use the Pages copy of a public asset as a fallback. Never put private run artifacts, audio, credentials or personal reports in Git merely to make them downloadable.

- [Asset table](../CDN.md)
- [jsDelivr GitHub documentation](https://www.jsdelivr.com/?docs=gh)
