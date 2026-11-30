# Pranav Pawar — profile customization

## Included
- Animated profile README and generated SVG cards in `cards/`
- Your supplied photograph (`source-photo.png`), processed grayscale source, and terminal ASCII portrait
- Python generators for the portrait, contribution heatmap, activity panel, and cards
- Daily GitHub Actions workflow for live contribution data

## Publish
1. Create or use the profile repository `pranav-4432/pranav-4432`.
2. Upload this repository's contents to the `pranav-portfolio` branch.
3. Run **Actions → Update profile art → Run workflow** once.
4. The workflow fetches public contribution activity for `pranav-4432`, regenerates the SVG assets, and commits them.
5. Merge the branch into the repository's default branch to make the README the public GitHub profile README.

The initial contribution snapshot is intentionally zeroed; it contains no previous owner's data. Real counts appear after the workflow successfully fetches your GitHub contribution calendar.

## Personal details to finish
- Add your LinkedIn URL and preferred contact email in `profile.json` and the footer of `README.md`.
- The prompt supplied B.E./B.Tech. as the education wording; update `profile.json` if you want the exact degree title, specialization, institute, or graduation year shown.
- Project descriptions and the reported invoice-processing impact can be edited in `scripts/render_readme_cards.py` and `profile.json`.

## Regenerate locally
Install `scripts/requirements.txt`, then run:

```bash
python scripts/prep_photo.py source-photo.png source-prepped.png
python scripts/make_ascii_svg.py source-prepped.png pranav-ascii.svg
python scripts/fetch_contributions.py
python scripts/render_heatmap_svg.py
python scripts/render_stats_svg.py
python scripts/render_readme_cards.py
```

The contribution fetch uses GitHub's public profile contribution page and does not require a token.
