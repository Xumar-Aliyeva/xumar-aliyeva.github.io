# site-menu Specification

## Purpose

Ziyarətçi hər səhifədən saytın əsas hissələrinə, klaviatura ilə isə birbaşa məzmuna keçə bilir.

## Requirements

### Requirement: Menyu səhifə boyu əlçatandır
Menyu səhifənin yuxarısında görünməli və səhifə sürüşəndə yuxarıda qalmalıdır (MUST).

#### Scenario: Səhifə sürüşür
- **WHEN** ziyarətçi səhifəni aşağı sürüşdürür
- **THEN** menyu yuxarıda qalır

#### Scenario: Alçaq ekran
- **WHEN** ekranın hündürlüyü 500 px-dən azdır
- **THEN** menyu səhifə ilə birgə sürüşür və ekranı tutmur

### Requirement: Böyük mətndə menyu kəsilmir
Mətn böyüyəndə və ya ekran dar olanda menyu linkləri yeni sətrə keçməli, başlığın üstünü örtməməlidir (MUST), A-05 və A-10.

#### Scenario: 200% mətn
- **WHEN** mətn 200% böyüdülüb və ekran 320 px-dir
- **THEN** bütün linklər görünür, üfüqi sürüşmə yoxdur, başlıq menyunun altında qalmır

### Requirement: Klaviatura ilə məzmuna keçid
Səhifənin ilk linki «Skip to content» olmalıdır (MUST), A-12.

#### Scenario: Tab düyməsi
- **WHEN** ziyarətçi səhifə açılandan sonra Tab basır
- **THEN** «Skip to content» görünür və fokus xətti var

### Requirement: Açıq səhifə göstərilir
Menyuda ziyarətçinin olduğu səhifənin və ya bölmənin linki qalın yazı və xətlə göstərilməli, ekran oxuyucuya da bildirilməlidir (MUST), A-09. Eyni anda yalnız bir link fərqlənir.

#### Scenario: About açıqdır
- **WHEN** ziyarətçi ana səhifədə About bölməsindədir
- **THEN** menyuda yalnız About qalın yazı və xətlə fərqlənir

#### Scenario: Bölməyə keçid
- **WHEN** ziyarətçi menyuda Work, About və ya Contact basır, ya da həmin bölməyə sürüşür
- **THEN** xətt həmin linkə keçir və menyu tərpənmir

#### Scenario: Case study
- **WHEN** ziyarətçi case study səhifəsindədir
- **THEN** menyuda Work fərqlənir

### Requirement: Menyu başqa düymələrlə üst-üstə düşmür
Səmadakı düymələr sabit menyunun altına düşəndə görünməməlidir (MUST).

#### Scenario: Work bölməsinə keçid
- **WHEN** ziyarətçi Work basır və ya səhifəni aşağı sürüşdürür
- **THEN** menyuya çatan düymə itir, yuxarı qayıdanda yenidən görünür

#### Scenario: Klaviatura
- **WHEN** ziyarətçi Shift+Tab ilə düyməyə qayıdır
- **THEN** düymə görünür və menyunun altında qalmır

### Requirement: Ekran oxuyucu üçün bir cari link
Menyuda `aria-current` eyni anda ən çoxu bir linkdə olmalı və ekrandakı seçimlə üst-üstə düşməlidir (MUST).

#### Scenario: Ana səhifə
- **WHEN** ziyarətçi ana səhifənin əvvəlindədir, sonra bir bölməyə keçir
- **THEN** əvvəldə yalnız ad, bölmədə yalnız həmin bölmənin linki caridir

#### Scenario: Case study-də Contact
- **WHEN** ziyarətçi case study-də Contact-a çatır, sonra yuxarı qayıdır
- **THEN** əvvəl yalnız Contact, qayıdanda yalnız Work caridir

### Requirement: Bölməyə keçid səhifəni yükləmir
Ziyarətçinin olduğu səhifədəki bölməyə keçid səhifəni yenidən yükləməməlidir (MUST).

#### Scenario: Kampaniya linki
- **WHEN** ziyarətçi /?utm_campaign=cv ünvanında Work, About və ya Contact basır
- **THEN** səhifə yenidən yüklənmədən həmin bölməyə keçir
