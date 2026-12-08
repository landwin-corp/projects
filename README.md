# Landwin Corp Projects

Commercial real estate research for Alhambra and nearby Rosemead in California's San Gabriel Valley.

- [Published wiki](https://landwin-corp.github.io/projects/)
- [Alhambra commercial listings](vault/Alhambra%20Listings.md)
- [Landwin references in city records](vault/Landwin%20City%20Records.md)

Open the `vault/` directory as an Obsidian vault and start at `Home.md`.

## Local preview

```sh
python -m pip install markdown-it-py==4.0.0
python src/build.py _site
python -m http.server 8000 --directory _site
```

Open http://localhost:8000. GitHub Actions builds pull requests and publishes the wiki from `main` using GitHub Pages.
