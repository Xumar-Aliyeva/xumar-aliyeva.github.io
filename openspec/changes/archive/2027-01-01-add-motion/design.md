# Design

## Context
Mənbə: D-09, Figma «Hərəkətli səma» və 2027-01-01-də göstərilən canlı nümunələr. Dizayner C1-i seçdi: real mənzərə, yüngül dalğa.

## Decisions
- **Dəniz WebGL ilə hesablanır**, video deyil. Video ağır olar və gecəyə keçidi göstərə bilməzdi. Alternativ: SVG dalğalar, dizayner onları az təbii saydı.
- **Kitabxana yoxdur** (T-01), öz kodumuzdur.
- **Dəniz yalnız ana səhifədə hərəkət edir.** Case study və 404-də eyni dəniz sakit kadrdır: oxumağa mane olmur, batareyaya qənaət edir.
- **Dayandırma düyməsi** (WCAG 2.2.2, A-08). Seçim brauzer bağlanana qədər qalır.
- **Saniyədə təxminən 30 kadr.** Cihaz çatdırmırsa, keyfiyyət azalır, sonra dəniz dayanır. Bölmə ekranda görünməyəndə hesablama dayanır.
- **Günəş G3, ay A1** (dizaynerin seçimi, 2027-01-01). Günəşin ortası ağa yaxındır, kənarı işığın içində əriyir: kəskin kənarlı narıncı disk çəkilmiş kimi görünürdü. Ayın tünd yerləri real ayın dənizlərinə uyğundur, səthi 7 KB-lıq şəkildir ki, telefonda hesablanmasın.
- **Dənizin səthi D1** (dizaynerin seçimi, 2027-01-01): işığın əksi xırda parıltılara bölünür, su üfüqdə səmanın rəngini alır, köpük demək olar yoxdur. Əvvəlki səthdə yaxındakı əks bütöv ləkə, köpük isə mərmər naxışı kimi görünürdü.
- **Ehtiyat görünüş CSS-dədir:** JavaScript və ya WebGL olmayanda sadə günəş və su.
- **Mətnin arxasında ulduz çəkilmir**, yazı aydın qalır.
- **Günəş suyun altında aya çevrilir**, açar tez-tez basılanda olduğu yerdən batır.
- **Say hello-da linklər bir rəngli suyun üstündədir**, dalğanın üstündə yox: kontrast sabitdir (6,3:1). Əvvəlki «hər dalğa bir linkdir» həllini dizaynerin S1 seçimi əvəz edir.
- **Say hello-nun mənzərəsi bölmə yaxınlaşanda çəkilir**, səhifənin açılışını ləngitmir.

## Risks / Trade-offs
- [Zəif telefonda hərəkət axıcı olmaya bilər] → keyfiyyət özü azalır, real telefonda yoxlanmalıdır.
- [Figma-dakı səma köhnəlib] → sayt əsasdır, Figma-ya yeni ekran şəkli əlavə oluna bilər.
