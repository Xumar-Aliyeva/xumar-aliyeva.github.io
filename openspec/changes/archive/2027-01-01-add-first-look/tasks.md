# Tasks

Razılıq: 2027-01-01, dizayner planı təsdiqlədi (hərəkətsiz). Əhatə: proposal, spec, design.

## 1. Əsas
- [x] 1.1 Astro, token-lər, şrift, mətn faylı. Yoxlama: build xətasızdır
- [x] 1.2 Menyu, giriş, mənzərə. Yoxlama: 390, 768, 1440 px, hər rejimdə Figma ilə üst-üstə qoyulub
- [x] 1.3 Day / Night. Yoxlama: scenario-lar

## 2. Yoxlama
- [x] 2.1 check_site.py. FAIL yalnız hələ qurulmayan hissələrin linkləridir (#work, #about, #contact)
- [x] 2.2 Dizayner 2027-01-01 təsdiqlədi. Girişin görünüşü tests/visual qovluğunda saxlanılıb (telefon və kompüter, gündüz və gecə)

## Verification
| Scenario | Necə | Nəticə | Tarix |
| --- | --- | --- | --- |
| Menyu sürüşəndə qalır | Chrome, 1440 × 600 | Keçdi | 2027-01-01 |
| Alçaq ekran | Chrome, 844 × 390, yalnız görünüş | Keçdi | 2027-01-01 |
| 200% mətn | Chrome, 320–2560 px | Keçdi | 2027-01-01 |
| Tab və fokus | Chrome, hər element | Keçdi | 2027-01-01 |
| JavaScript-siz | Chrome | Keçdi | 2027-01-01 |
| Cihazın rejimi, seçim, ay və günəş | Chrome | Keçdi | 2027-01-01 |

Yoxlanmadı: real iPhone və Android, Safari, ekran oxuyucu.

## Workflow follow-up
- About linki müvəqqəti `#about`-dur (`site.yaml`), səhifə qurulanda `/about/` olur
- Animasiyalar və hover keçidləri (D-09) ayrıca change
- Inter şrifti ₼ işarəsi olan hissə ilə birgə əlavə olunur

