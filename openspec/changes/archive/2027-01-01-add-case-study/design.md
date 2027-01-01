# Design

## Context
Mənbə: Figma, Hi-fi səhifəsi, ekranlar 03, 08, 13, gecə variantları, açıq design system halı və 200% yoxlaması. Oxundu: 2027-01-01.

## Decisions
- **Bir şablon, bir məzmun faylı.** Yeni layihə üçün kod yazılmır. Alternativ: MDX, onda dizayner mətnin içində kodla qarşılaşar.
- **Figure 4 və 11 mətn və CSS ilə qurulub, şəkil deyil.** Oxunur, böyüdülür, telefonda kəskin qalır. Yalnız komponentlərin nümunəsi şəkildir.
- **Şriftin üç işarəsi ayrıca kəsilib** (3 KB). Tam fayllar təxminən 180 KB-dır.
- **Bağlı hal yalnız JavaScript işləyəndə var** (`scripting: enabled`). Əks halda design system həmişə açıqdır.
- **Sıra yalnız sürüşəndə klaviatura sırasına düşür.** Kompüterdə boş dayanacaqlar yaranmır.
- **Proqramın azərbaycanca sözləri `lang="az"` alır**, siyahısı məzmun faylındadır (WCAG 3.1.2).
- **Figma-dan fərq:** kompüterdə «MemoSpend» başlığında «p» hərfinin aşağısı Figma-da mətn çərçivəsi ilə kəsilir, saytda tam görünür.

## Risks / Trade-offs
- [Mətn 200%, ekran 320 və ya 768 px] → dar sütunda bir neçə uzun söz iki sətrə bölünür, heç nə kəsilmir.
