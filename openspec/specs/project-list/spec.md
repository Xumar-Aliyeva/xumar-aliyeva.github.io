# project-list Specification

## Purpose

Ziyarətçi dizaynerin layihələrini ana səhifədə görür və maraqlandığını aça bilir.

## Requirements

### Requirement: Layihə məzmun faylından yaranır
Hər layihə öz məzmun faylından kart kimi yaranmalı, yeni layihə üçün kod dəyişməməlidir (MUST), T-02.

#### Scenario: Yeni layihə
- **WHEN** layihələr qovluğuna yeni fayl və şəkil əlavə olunur
- **THEN** ana səhifədə sıra nömrəsinə uyğun yerdə yeni kart görünür

### Requirement: Bir və çox layihə
Birinci layihə böyük kartda olmalı, qalanları planşet və kompüterdə iki-iki, telefonda alt-alta düzülməlidir (MUST).

#### Scenario: Üç layihə
- **WHEN** üç layihə var və ekran 768 px və ya daha enlidir
- **THEN** birinci kart bütün eni tutur, ikinci və üçüncü yan-yanadır və eyni hündürlükdədir

#### Scenario: Böyük mətn
- **WHEN** mətn 200% böyüdülür
- **THEN** mətn şəklin üstünə düşmür və kəsilmir

### Requirement: Kart bütünlüklə linkdir
Kartın istənilən yerinə basanda layihənin səhifəsi açılmalı, ekran oxuyucu linki layihənin adı ilə oxumalıdır (MUST), A-11.

#### Scenario: Klaviatura
- **WHEN** ziyarətçi Tab ilə karta gəlir
- **THEN** bütün kartın ətrafında fokus xətti görünür

### Requirement: Kartın düyməsi hər rejimdə seçilir
«View case study» düyməsi gündüz və gecə kartın fonundan və öz yazısından aydın fərqlənməlidir (MUST), A-02.

#### Scenario: Gecə
- **WHEN** gecə rejimi seçilib
- **THEN** düymə açıq, yazısı tünd rəngdədir, siçan üstündə olanda da oxunur

### Requirement: Layihə səssizcə itmir
Hər layihənin slug-u fərqli olmalı, əks halda sayt yığılmamalıdır (MUST).

#### Scenario: Eyni və ya unudulmuş slug
- **WHEN** iki layihə faylında eyni slug var, slug yoxdur və ya səhv yazılıb
- **THEN** yığılma dayanır və mesajda fayllar göstərilir

### Requirement: Kart siçana cavab verir
Siçan kartın üstündə olanda ekranlar bir az qalxmalı, çəkiləndə qayıtmalıdır (MUST), D-09.

#### Scenario: Siçan
- **WHEN** ziyarətçi siçanı kartın üstünə gətirir
- **THEN** ekranlar qalxır, kartın aşağısında boşluq görünmür

#### Scenario: Toxunma ekranı
- **WHEN** cihazda siçan yoxdur
- **THEN** kart hərəkətsizdir

### Requirement: Ox linkin hara getdiyini göstərir
Saytın daxilində açılan kartda → oxu, başqa sayta gedən linkdə ↗ oxu olmalıdır (MUST).

#### Scenario: Kart
- **WHEN** ziyarətçi layihə kartını görür
- **THEN** «View case study» yanında → var, basanda səhifə həmin vərəqdə açılır
