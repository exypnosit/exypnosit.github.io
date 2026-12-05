# Site build scripts

These Python scripts generate the HTML pages in the repo root. This folder is not published: GitHub Pages (Jekyll) skips folders that start with an underscore.

- `build.py`: page template (head, navigation, footer, structured data) and the homepage, services overview, contact, privacy and guides index pages.
- `services_content.py`: copy for the four service pages.
- `guides_content.py`: copy for the five guides.

## Rebuild

Needs Python 3.8 or later, no extra packages.

```
git clone https://github.com/exypnosit/exypnosit.github.io site
python3 -I site/_build/build.py site
```

This rewrites the HTML files in `site/`; it doesn't touch `css/`, `js/` or `images/`. Commit the changed HTML files. Edit the copy in the `*_content.py` files or `build.py`, never the generated HTML, or the next rebuild will undo the change.

Copy style: no unnecessary hyphens ("out of hours", "meeting room"); no phone number, client names, testimonials or photos of the client's own work.
