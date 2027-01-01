# Design

## Context
Mənbə: Figma, Hi-fi səhifəsi, ekranlar 01, 02, 06, 07, 11, 12 və gecə variantları. Oxundu: 2027-01-01.

| Figma komponenti | Kod | Hallar |
| --- | --- | --- |
| Project card, Project card sample | `ProjectCard.astro` | böyük, kiçik, focus. Şəklin qalxması animasiya mərhələsindədir |
| Button, Secondary | `ProjectCard.astro` içində | default, hover, pressed |
| Say hello, Wave link | `Contact.astro` | focus, telefonda hover. Dalğanın yellənməsi animasiya mərhələsindədir |

## Decisions
- **Kartda bir link var, o, bütün kartı örtür.** Ekran oxuyucu bir dəfə oxuyur, düymənin öz hover rəngi qalır. Alternativ: bütün kartı linkə salmaq, onda bütün mətn link adı kimi oxunur.
- **Kart üçün 3 telefon ekranı və ya 1 şəkil.** Yeni layihə telefon tətbiqi olmaya bilər. Kod dəyişmir.
- **Kompüterdə mətn böyüyüb sığmayanda şəkil aşağı keçir.** Figma-da belə hal yoxdur, əks halda mətn şəklin üstünə düşərdi.
- **Telefonda iri mətnlə «Say hello» iki sətrə keçir.** Əks halda gecə ağ mətn ağ ayın üstündə oxunmur.

## Risks / Trade-offs
- [İki layihə olanda ikinci kartın yanı boş qalır] → Figma-da belə hal yoxdur, ikinci layihə əlavə olunanda dizaynerdən soruşulur.
