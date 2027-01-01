# Design

## Context
Mənbə: Figma, Hi-fi səhifəsi, ekranlar 01, 06, 11 və gecə variantları. Oxundu: 2027-01-01.

| Frame | Node | Kod | Təsdiq |
| --- | --- | --- | --- |
| 01 Home, 01 Home gecə | 61:709, 112:22567 | `HomeHero`, `Sky`, `Menu` | hə, 2027-01-01 |
| 06 Home, 06 Home gecə | 61:954, 112:24495 | eyni | hə, 2027-01-01 |
| 11 Home, 11 Home gecə | 79:23591, 112:26545 | eyni | hə, 2027-01-01 |

| Figma komponenti | Kod | Hallar |
| --- | --- | --- |
| Menu, Menu link | `Menu.astro` | default, hover, focus. Current: About qurulanda |
| Button, Primary | `Button.astro` | default, hover, pressed, focus |
| Theme switch | `ThemeSwitch.astro` | Day, Night, focus. Hover Figma-da yoxdur, əlavə edilməyib |
| Günəş və dalğalar | `Seascape.astro` | gündüz, gecə |

## Decisions
- **Menyunun görünməyən nüsxəsi səmada yer tutur.** Səbəb: mətn böyüyüb menyu ikinci sətrə keçəndə başlıq onun altında qalmır, JavaScript lazım olmur. Alternativ: sabit boşluq, 200% mətndə pozulur.
- **Dalğalar, günəş və ulduzlar ayrı elementlərdir.** Dalğa enə uzanır, günəş dairə qalır. Alternativ: bir şəkil, enli ekranda günəşi kəsir.
- **Paketdə çatmayan iki yazı ölçüsü Figma-dan götürüldü:** menyudakı ad (`--text-menu-name`) və açar (`--text-switch`).
- **Açarın çərçivəsi ölçüyə təsir etmir.** Seçim dəyişəndə yazı yerindən oynamır. Figma-da 2 px oynayır.
- **1440 px-dən enli ekran** dizaynda yoxdur: səma enə uzanır, mətn mərkəzdə qalır.

## Risks / Trade-offs
- [`npm audit`: svgo-nun içindəki paketlərdə xəbərdarlıq] → yalnız build alətidir, ziyarətçiyə çatmır. Astro yenilənəndə baxılır.
