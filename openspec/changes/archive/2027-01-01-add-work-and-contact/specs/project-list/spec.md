# Spec Delta

## Purpose
Ziyarətçi dizaynerin layihələrini ana səhifədə görür və maraqlandığını aça bilir.

## ADDED Requirements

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
