# Hot Lunch Coordinator Handbook

A small static website that documents how to run a school hot lunch program on
the **Munch a Lunch** platform. Written by a parent volunteer to help the
coordinators who come next — at this school and others.

Built with [MkDocs](https://www.mkdocs.org/) +
[Material for MkDocs](https://squidfunk.github.io/mkdocs-material/). Every page
is plain Markdown in `docs/`.

> **Informational only.** Not affiliated with or endorsed by Munch a Lunch, the
> school, or the PAC.

## The one rule

**Never put vendor names, contacts, the do-not-use list, or anyone's personal
info on this public site.** Those live only in the private handoff document (see
`PRIVATE/vendor-appendix-TEMPLATE.md`, which is git-ignored). Everything in
`docs/` is public.

## Editing content (no Git knowledge needed)

On the live site, click the **pencil icon** at the top of any page. It opens
the file on GitHub; edit it there and click **Propose changes**. GitHub makes a
pull request for you; merging it updates the site automatically.

## Running it locally (optional)

Requires Python 3.

```bash
pip install mkdocs-material
mkdocs serve     # preview at http://127.0.0.1:8000
mkdocs build     # outputs the static site to ./site
```

## Publishing on GitHub Pages

1. Push this repo to GitHub.
2. Add the workflow below as `.github/workflows/deploy.yml`.
3. In the repo: **Settings → Pages → Source = GitHub Actions**.
4. Update `site_url`, `repo_url`, and `edit_uri` in `mkdocs.yml`.

```yaml
name: Deploy site
on:
  push:
    branches: [main]
permissions:
  contents: write
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with: { python-version: "3.x" }
      - run: pip install mkdocs-material
      - run: mkdocs gh-deploy --force
```

## License

Content is licensed [CC BY 4.0](LICENSE.md) — reuse and adapt it freely for
your own school, with attribution.
