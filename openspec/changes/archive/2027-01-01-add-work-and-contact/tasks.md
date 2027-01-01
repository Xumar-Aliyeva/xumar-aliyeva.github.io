# Tasks

Razılıq: 2027-01-01, dizayner Selected work və Say hello-ya başlamağı təsdiqlədi. Əhatə: proposal, spec, design.

## 1. Qurulma
- [x] 1.1 Layihə kartları. Yoxlama: Figma ilə müqayisə, bir və üç layihə (nümunə layihələr yalnız müvəqqəti nüsxədə)
- [x] 1.2 Say hello. Yoxlama: Figma ilə müqayisə, üç link

## 2. Yoxlama
- [x] 2.1 check_site.py. FAIL yalnız hələ qurulmayan səhifələrin linkləridir (/work/memospend/, #about)
- [x] 2.2 Təsdiqlənmiş giriş dəyişməyib (visual_check.py: 4 şəkildən 3-ü eynidir, birində 175 piksel 1–2/255 fərqlənir, gözlə görünmür)
- [x] 2.3 Dizayner 2027-01-01 təsdiqlədi. Ana səhifənin bütün görünüşü tests/visual qovluğundadır (telefon və kompüter, gündüz və gecə)

## Verification
| Scenario | Necə | Nəticə | Tarix |
| --- | --- | --- | --- |
| Yeni layihə, üç layihə | Chrome, müvəqqəti nüsxə, 360, 768, 1440 px | Keçdi | 2027-01-01 |
| Böyük mətn | Chrome, 16 en, 100–200% | Keçdi | 2027-01-01 |
| Kart linki, menyudan keçid, klaviatura | Chrome | Keçdi | 2027-01-01 |

Yoxlanmadı: real iPhone və Android, Safari, ekran oxuyucu.

## Workflow follow-up
- Case study səhifəsi qurulanda memospend.yaml-ın qalan sahələri schema-ya əlavə olunur
