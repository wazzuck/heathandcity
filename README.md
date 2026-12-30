# Heath & City Technology Hampstead Showcase

Static multi-page website for Heath & City Technology Hampstead, describing
private, on-premises local AI office systems for boutique practices across
Hampstead, North West (NW) London (`NW3`, `NW6`, `NW8`, `NW11`, `N6`),
Harley Street, and The City. Built with zero bundlers or server frameworks.

Includes the full-screen five-scene Two-Shot Architectural Cinema Opener
and interactive Hardware Tour on `/`, the sticky desktop left section rail
matching `/features/`, the eight-workflow interactive demo suite
(`/demo/`), the features catalogue (`/features/`), and local buyer tools
(`/tools/`, including the Office Hardware Matcher).

---

## 1. Quick Start (Step by Step)

1. Start the local preview server from the repository root:
   ```bash
   python3 scripts/serve_local.py
   ```
2. Open `http://127.0.0.1:8080/` or `http://127.0.0.1:8080/demo/`.
3. Run the verification, privacy, and responsive checks before committing:
   ```bash
   python3 scripts/verify_site.py
   python3 scripts/verify_no_private_data.py
   python3 scripts/verify_responsive.py
   ```

---

## 2. Rebuilding Hero Cinema Assets

Desktop (`16:9` Quad High Definition (QHD)) and portrait mobile (`9:16`)
hero MP4s and Frame-0 WebP posters are encoded from external 5K PNG masters
via Pillow and system `ffmpeg` (with `imageio-ffmpeg` fallback):

```bash
python3 scripts/build_hero_demo.py --scene all \
  --assets-dir ~/.cache/heathandcity-hero-assets/upscaled_4x
```

See `docs/HERO_VIDEO_PIPELINE.md` for the full image-generation, 5K neural
upscaling, UI compositing, encoding, and website integration guide.

---

## 3. Brand Configuration & Hosting

1. Brand strings and contact details live in `js/config.js` (`SITE_CONFIG`)
   and bind automatically to `[data-brand-*]` nodes via `js/app.js`.
2. Push `main` to GitHub for GitHub Pages (`.` root, `.nojekyll` present).
3. No custom HTTP headers, `SharedArrayBuffer`, Cross-Origin Opener Policy
   (COOP), or Cross-Origin Embedder Policy (COEP) settings are required.
4. The site can be deployed to Cloudflare Pages with zero code changes.
