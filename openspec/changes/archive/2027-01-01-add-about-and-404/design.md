# Design

## Context
Mənbə: Figma, Hi-fi səhifəsi, ekranlar 04, 05, 09, 10, 14, 15 və gecə variantları. Oxundu: 2027-01-01.

## Decisions
- **Bir səma komponenti, üç görünüş** (`Sky.astro`, `view`). Fərq yalnız hündürlük, günəşin və dalğaların yeridir. Alternativ: hər səhifəyə ayrı mənzərə, onda dalğanı dəyişəndə üç yerdə düzəltmək lazım olar.
- **Yuxarı ulduzlar səmanın yuxarısına, aşağı ulduzlar dənizə bağlıdır.** Figma-da hündürlük dəyişəndə belədir.
- **Case study səhifəsi `title` görünüşünü işlədəcək.** Başlanğıc paketində ölçüləri About ilə eynidir, yalnız başlıq fərqlidir.

## Risks / Trade-offs
- [320 px enli ekranda «About me» iki sətrə keçir] → kəsilmir, 360 px-dən bir sətirdir.
