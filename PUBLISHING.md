# Publishing thedialoguebehindthebusiness.com

One source of truth, so a guest photo or card can never silently revert again
(as Greta Merritt's headshot and Joseph D. Smith's rectangular name card did
on Dec 23, 2026, when an out-of-date staging copy was published).

## The rule

- The master copy is the Muse artifact `the-dialogue-behind-the-business`
  (`index.html` + `assets/`). Edit there first, always.
- This repo holds a **generated** single-file `index.html` with the `assets/`
  photos inlined as data URIs. Never hand-edit it, and never publish from an
  old staging folder or a downloaded copy.
- `og-image.jpg` lives only in this repo. A sync must never delete or
  replace it; `og:image` in `index.html` points at it.
- The one canonical staging folder is `~/workspace/your_files/dialogue-publish`.
  Regenerate its `index.html` fresh from the artifact on every publish.

## Verify before every push

1. Joseph D. Smith's card uses his real headshot
   (`assets/joseph-d-smith.jpg`, approved Dec 24, 2026) in the same
   `.guest-photo` frame as the other guests — rounded corners, no gold
   border — never the old JS name-card placeholder. His approved v5 card (Dec 24, 2026): shortened specialty in the rounded-corner .g-specialty panel, complete bio lead, full original specialty + remaining bio behind Read more, four oval links (4thand1flow.app, 4thand1mobile.com, Instagram, LinkedIn).
2. Every guest photo is present — Dr. Tana M. Session, Greta Merritt,
   Tonya Scott, Joseph D. Smith, Martin Taylor II (Photo B only — sweater/blazer, no tie, approved
   Dec 24, 2026, with Facebook oval to
   facebook.com/MartinTaylorFuneralHome) — with embedded bytes matching the
   artifact's `assets/`.
3. `og:image` still points at `og-image.jpg`, and that file is untouched.

Run `python3 scripts/guest-card-guard.py` in this repo before every push —
it re-checks all three and fails loudly if any regress. (A GitHub Actions
workflow version is staged at `.github/workflows/guest-card-guard.yml` in the
canonical staging folder; the Muse GitHub App lacks workflow-write permission,
so it could not be pushed on Dec 23, 2026.) After pushing, open the live
Guests page (https://thedialoguebehindthebusiness.com/#guests) and confirm
Joe's headshot and all guest photos before calling it done.
