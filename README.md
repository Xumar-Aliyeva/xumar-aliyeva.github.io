# Portfolio saytı

Xumar Aliyeva-nın şəxsi portfolio saytı. Astro və adi CSS ilə qurulub.

## Mətni dəyişmək
Menyu, ana səhifə, About, 404 və Say hello mətnləri `src/content/site.yaml` faylındadır. Case study mətnləri layihənin öz faylındadır: `src/content/projects/memospend.yaml`. Dırnaqdan və ya iki nöqtədən sonrakı yazını dəyişin, qalanına toxunmayın. Sahə silinsə və ya adı səhv yazılsa, sayt yığılmır və səhvin yerini deyir.

## Yeni layihə əlavə etmək
1. Şəkilləri `src/assets/images/LAYİHƏ/` qovluğuna qoyun. Kart üçün 3 telefon ekranı və ya 1 şəkil lazımdır.
2. `src/content/projects/memospend.yaml` faylının nüsxəsini yaradın, adını dəyişin (məsələn `yeni-layihe.yaml`) və mətnləri yazın.
3. **`slug` sətrini mütləq dəyişin.** O, səhifənin ünvanıdır (`/work/SLUG/`) və hər layihədə fərqli olmalıdır: kiçik ingilis hərfləri, rəqəm və tire, məsələn `yeni-layihe`. İki layihədə eyni `slug` olsa, sayt yığılmır və hansı fayllarda olduğunu deyir.
4. `order` sıranı göstərir: 1 olan layihə böyük kartdadır.
5. `sections` case study-nin bölmələridir. Hər bölmədə mətn və şəkillər var. Bölməyə `link: Qısa ad` yazsanız, səhifənin əvvəlindəki «On this page» siyahısına düşür. Səhifə bu fayldan özü yaranır.

Şəkil növləri (`layout`): `screens` telefon ekranları, `cards` enli kartlar, `logos` loqo və ikonlar. Telefon ekranını 840 px enində qoyun, sayt kiçik ölçülərini özü hazırlayır.

## Rəng və ölçü
`src/styles/tokens.css`. Adlar Figma-dakı ilə eynidir. ₼, ə və ⚠ işarələri Inter şriftindən götürülür (`src/styles/fonts-inter.css`).

## Hərəkət və dəniz
Müddətlər `src/styles/tokens.css` faylının sonundadır (`--duration-…`). Cihazda «hərəkəti azalt» seçilibsə, heç nə tərpənmir.
Səmadakı mənzərə: `src/lib/sea.ts` (buludlar, ulduzlar, dalğanın hündürlüyü `WAVE_HEIGHT`), `src/lib/sun.ts` (günəş), `src/lib/moon.ts` (ay; səthinin şəkli `src/assets/images/moon.webp`, foto deyil, sayt üçün kodla yaradılıb) və `src/lib/sea-shader.ts` (suyun rəngi, köpük). Dəniz yalnız ana səhifədə hərəkət edir, dayandırma düyməsi var.

## Ziyarətlərin sayı
Statistika https://xumar.goatcounter.com ünvanındadır (giriş parolladır). Səhifələr və LinkedIn, Behance, Email, prototype klikləri (`click-…`) sayılır. Cookie yoxdur, şəxsi məlumat saxlanmır. Söndürmək üçün `src/content/site.yaml`-dəki `analytics` sətrini silin. Skript: `public/count.js` (GoatCounter, ISC lisenziyası), dəyişdirilmir.

Öz girişləriniz sayılmasın deyə hər cihazda bir dəfə saytı `#toggle-goatcounter` ilə açın.

## Kompüterdə açmaq
Node.js lazımdır (versiyası `.nvmrc` faylındadır).

    npm install
    npm run dev

Sonra brauzerdə http://localhost:4321 ünvanını açın.

## Yoxlamaq

    npm run build
    python3 scripts/check_site.py .

## Yayımlamaq
Sayt GitHub Pages-dədir. `main` branch-ına düşən hər dəyişiklik özü yoxlanır və yayımlanır (`.github/workflows/deploy.yml`). Yoxlama keçməsə, açıq sayt dəyişmir. Nəticə repository-nin Actions bölməsindədir.

Mətni GitHub-da dəyişmək: faylı açın (məsələn `src/content/site.yaml`), karandaş işarəsinə basın, mətni dəyişin, **Commit changes** basın. Bir neçə dəqiqəyə sayt yenilənir.

Repository-nin adı `İSTİFADƏÇİ.github.io` olmalıdır. Öz domeni qoşulanda `astro.config.mjs`-dəki `site` sətri dəyişir.

Mətnlər, dizayn və şəkillər Xumar Aliyeva-ya məxsusdur, icazəsiz istifadə olunmur.
