# Tasks

Razılıq: 2027-01-01, dizayner animasiyalara başlamağı təsdiqlədi. Əhatə: proposal, spec, design.

## 1. Qurulma
- [x] 1.1 Açılış və rejim keçidi. Yoxlama: kadrlar və müddətlər Figma ilə
- [x] 1.2 Kart, Say hello, hover rəngləri. Yoxlama: siçan, klaviatura, toxunma
- [x] 1.3 C1 mənzərəsi bütün səhifələrdə. Yoxlama: 15 en, 3 mətn ölçüsü, kontrast, dayandırma, ehtiyat görünüş
- [x] 1.4 Say hello-nun yeni mənzərəsi, S1. Yoxlama: 390, 768, 1440 px, kontrast, hover

## 2. Yoxlama
- [x] 2.1 check_site.py: 5 saniyə qaydası və reduced motion
- [x] 2.2 Səmadan başqa hissələr dəyişməyib (visual_check.py)
- [x] 2.3 Dizayner hərəkətə baxıb təsdiqləyir (2027-01-01: C1, S1, G3, A1, D1)

## Verification
| Scenario | Necə | Nəticə | Tarix |
| --- | --- | --- | --- |
| Açılış, rejim keçidi, tez-tez dəyişmək | Chrome, 390, 768, 1440 px, kadr-kadr | Keçdi | 2027-01-01 |
| Kart, Say hello, siçan, klaviatura, toxunma | Chrome | Keçdi | 2027-01-01 |
| Hərəkət azaldılıb | Chrome, reduced motion | Keçdi | 2027-01-01 |

Safari-nin mühərriki (WebKit) ilə də yoxlanılıb. Yoxlanmadı: real iPhone.
