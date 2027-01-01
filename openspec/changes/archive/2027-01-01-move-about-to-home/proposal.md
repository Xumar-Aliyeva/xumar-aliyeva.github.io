# Proposal

## Why
Menyuda Work və Contact səhifəni sürüşdürür, About isə başqa səhifə açırdı. Ziyarətçiyə bu, blokun itməsi kimi görünürdü. About mətni üç abzasdır, ayrıca səhifəyə ehtiyac yoxdur.

## What Changes
- About ana səhifənin bölməsidir: giriş, Selected work, About me, Say hello. /about/ səhifəsi yoxdur.
- Girişdə olan «Hi, I’m Xumar…» cümləsi About-da təkrarlanmır.
- Gecə rejimində kartdakı düymə açıq rəngdədir.
- İki layihədə eyni slug olanda sayt yığılmır.

Daxil deyil: yeni mətn, yayım.

## Capabilities
### New Capabilities
- `about-section`: ana səhifədə haqqımda bölməsi
### Modified Capabilities
- `about-page`: ləğv olunur
- `site-menu`: About bölməyə aparır
- `project-list`: kart düyməsinin kontrastı, slug qoruması

## Impact
src/components/About.astro, src/lib/menu.ts, src/content.config.ts, tokens.css. Qaydalar: T-02, A-02, A-09.
