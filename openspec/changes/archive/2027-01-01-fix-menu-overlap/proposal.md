# Proposal

## Why
Work bölməsinə keçəndə Day / Night açarının yarısı menyunun altından görünürdü. Case study-də test nəticəsi və prototype səhifənin əvvəlində yox idi.

## What Changes
- Menyunun altına düşən düymə yumşaq itir, aralananda qayıdır. Klaviatura fokusu olanda görünür.
- Telefonda menyunun sağ boşluğu sol boşluqla eynidir.
- Case study-nin əvvəlində «Try the prototype» linki və «Seen in testing» sətri var.
- Giriş mətnində iqtisad təhsili yazılır.
- Saytın ünvanı yalnız astro.config.mjs-dədir.

Daxil deyil: case study-də bölmələrə keçid, mətnin qısaldılması, CV.

## Capabilities
### Modified Capabilities
- `site-menu`: səmadakı düymələrlə üst-üstə düşmür
- `case-study`: prototype linki və test nəticəsi

## Impact
src/lib/under-menu.ts, Sky.astro, Menu.astro, work/[slug].astro, content.config.ts, məzmun faylları, astro.config.mjs, deploy.yml.
