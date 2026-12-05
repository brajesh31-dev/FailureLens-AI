# Frequently asked questions

**Does Pages run the application?** Pages serves a project presentation and setup reference. Run the research environment with [Docker](DOCKER.md) or [native development](INSTALLATION.md).

**Do I need a provider key?** Saved-case replay uses synthetic data. Live research and provider-mediated voice have separate credential requirements. See [Configuration](CONFIGURATION.md).

**Can I analyze a private company?** The product focuses on U.S. public-company evidence and SEC identity. Unsupported companies can return no match.

**What is a verified claim?** The application's deterministic checks confirm eligible citations and matching numeric tokens. Read the underlying evidence and interpret units, period and context. See [Financial methodology](docs/financial.md).

**How do I export a report?** Switch to Final report and use Print report. Preserve any synthetic data disclosure.

**Where is my data?** Compose uses a PostgreSQL volume and native development defaults to SQLite. See [Data model](DATA_MODEL.md) and [Privacy](PRIVACY.md).
