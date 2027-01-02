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
Statistika https://xumar.goatcounter.com ünvanındadır və yalnız hesabın sahibinə açıqdır. Səhifələr və LinkedIn, Behance, Email, prototype klikləri (`click-…`) sayılır. Söndürmək üçün `src/content/site.yaml`-dəki `analytics` sətrini silin. Skript: `public/count.js` (GoatCounter, ISC lisenziyası), dəyişdirilmir.

Aşağıdakılar 2027-01-02 tarixində xidmətin [məxfilik səhifəsi](https://www.goatcounter.com/privacy), açıq kodu və hesabın ayarları ilə yoxlanılıb.

**Brauzer hər ziyarətdə göndərir:** səhifənin ünvanı və adı, istinad ünvanı (ziyarətçinin gəldiyi səhifə), ünvanın `?`-dən sonrakı hissəsi bütövlükdə, ekranın eni, avtomatik brauzer əlaməti. Hər sorğu kimi, IP ünvanı və brauzerin adı (User-Agent) da serverə çatır.

**Xidmət saxlayır:** səhifələr və kliklər, istinad mənbələri, brauzer, sistem, ekran ölçüsü, ölkə və bəzi ölkələrdə region. Bunlar ümumi say kimi saxlanır: ayrı-ayrı ziyarətlərin siyahısı və dil ayarda söndürülüb. Saxlama müddəti qoyulmayıb, yəni özü silinmir.

**Xidmət saxlamır:** IP ünvanı və tam User-Agent. Təkrar ziyarəti tanımaq üçün onlar 8 saata qədər yalnız serverin yaddaşında qalır. Ziyarətçinin cihazında cookie yaradılmır.

**URL parametrləri:**
- `utm_source`, `ref`, `src`, `source` istinad mənbəyi, `utm_campaign`, `campaign` kampaniya adı kimi saxlanır. Nümunə: `/?utm_campaign=cv`.
- Başqa parametrlər də göndərilir, amma ana səhifədə və case study-də statistikaya yazılmır.
- Mövcud olmayan ünvanda (404) parametrlər ünvanın hissəsi kimi saxlanıla bilər.

Ona görə linkin parametrinə ad, email və başqa şəxsi məlumat yazmayın.

Öz girişləriniz sayılmasın deyə hər cihazda bir dəfə saytı `#toggle-goatcounter` ilə açın. Seçim həmin brauzerdə saxlanır, ikinci dəfə açanda sayma yenidən qoşulur.

## Kompüterdə açmaq
Node.js lazımdır (versiyası `.nvmrc` faylındadır).

    npm install
    npm run dev

Sonra brauzerdə http://localhost:4321 ünvanını açın.

## Yoxlamaq

    npm run build
    python3 scripts/check_site.py .

Görünüş: GitHub hər dəyişiklikdən sonra saytı `tests/visual`-dakı təsdiqlənmiş şəkillərlə müqayisə edir (Actions → Visual check). Qırmızı nəticə yayımı dayandırmır: görünüş dəyişib deməkdir. Fərqi göstərən şəkillər run səhifəsindəki «visual-result» faylındadır. Dəyişiklik qəsdəndirsə, görünüşə baxıb təsdiqləyəndən sonra etalonları Actions → Visual update → Run workflow ilə yeniləyin. Yeni layihə səhifəsi `.github/workflows/visual-update.yml`-dəki siyahıya da əlavə olunur. Etalonlar GitHub-da çəkilir: başqa kompüterdə şrift fərqli çəkilir və yalançı fərq yaranır.

## Yayımlamaq
Sayt GitHub Pages-dədir. `main` branch-ına düşən hər dəyişiklik özü yoxlanır və yayımlanır (`.github/workflows/deploy.yml`). Yoxlama keçməsə, açıq sayt dəyişmir. Nəticə repository-nin Actions bölməsindədir.

Mətni GitHub-da dəyişmək: faylı açın (məsələn `src/content/site.yaml`), karandaş işarəsinə basın, mətni dəyişin, **Commit changes** basın. Bir neçə dəqiqəyə sayt yenilənir.

Repository-nin adı `İSTİFADƏÇİ.github.io` olmalıdır. Öz domeni qoşulanda `astro.config.mjs`-dəki `site` sətri dəyişir.

Mətnlər, dizayn və şəkillər Xumar Aliyeva-ya məxsusdur, icazəsiz istifadə olunmur.
