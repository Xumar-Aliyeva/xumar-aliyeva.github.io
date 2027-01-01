# Proposal

## Why
Sayt sakit, amma canlı görünməlidir: günəş və dəniz saytın əsas mövzusudur. Hover hərəkəti nəyin kliklənən olduğunu göstərir.

## What Changes
- Dizaynerin seçdiyi yeni mənzərə (C1, 2027-01-01): real səma, günəş, ay, buludlar və dalğalı dəniz bütün səhifələrdə.
- Ana səhifədə günəş və ya ay qalxır, dəniz daim hərəkət edir, dayandırma düyməsi var.
- Rejim dəyişəndə rənglər yumşaq keçir, ana səhifədə günəş batır, ay qalxır (və əksinə).
- Siçan layihə kartına gələndə ekranlar qalxır.
- Say hello eyni mənzərədədir (S1, 2027-01-01): linklər tünd suyun üstündədir, linkə gələndə dəniz hərəkət edir.
- Düymə və menyuda hover rəngi yumşaq dəyişir.

Daxil deyil: yayım.

## Capabilities
### Modified Capabilities
- `home-hero`: açılış hərəkəti
- `site-theme`: keçid
- `project-list`: kartın hover hərəkəti
- `contact`: yeni mənzərə və hərəkət

## Impact
Yeni paket yoxdur: CSS, canvas və WebGL, təxminən 11 KB. D-09-un günəş və dalğa hissəsi, Figma-dakı səma bu qərarla dəyişib. Qaydalar: A-06, A-08, D-09, D-10, handoff-un «Keçid» hissəsi.
