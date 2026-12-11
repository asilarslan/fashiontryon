# fashiontryon.app

Static site for the iOS app **Fashion Try On** (App Store id6749896626), hosted on GitHub Pages.

- `python3 build.py` builds everything from `content/` (EN, DE, ES, FR).
- `python3 build.py --ping` notifies IndexNow after a deploy.
- `content/home_<lang>.py`: UI strings + tools (size converter, try-on photo checklist).
- `content/pages_<lang>.py`: 20 pages per language (clothing types, occasions, guides).
- `privacy_policy.html`, `terms_of_use.html`, `support.html` are hand-written (linked from the App Store) and not generated.
- Images in `assets/img` are real app screenshots and real try-on results. Ratings are shown only with 10+ ratings.
