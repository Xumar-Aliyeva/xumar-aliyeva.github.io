# Proposal

## Why
Dizayner girişdəki «with a background in economics» sözlərini artıq sayır: bu, About-da var. Kampaniya linki ilə açılan səhifədə menyu ilk klikdə səhifəni yenidən yükləyirdi. Etalon şəkillər köhnəlmişdi və avtomatik müqayisə olunmurdu (WEB-02).

## What Changes
- Giriş və axtarış təsviri əvvəlki təsdiqlənmiş mətnə qayıdır, mətn sahəsinin eni də.
- Menyu linkləri səhifənin ünvanındakı parametri saxlayır.
- Etalon şəkillər yenilənir və GitHub-da müqayisə olunur.

## Capabilities
### Modified Capabilities
- `site-menu`: bölməyə keçid səhifəni yenidən yükləmir

## Impact
site.yaml, Intro.astro, menu.ts, tests/visual, visual.yml, visual-update.yml, README.md.
