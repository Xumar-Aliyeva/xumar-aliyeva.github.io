# case-study Specification

## Purpose

Ziyarətçi layihənin problemini, qərarlarını və nəticəsini oxuyur, ekranları izahı ilə görür.

## Requirements

### Requirement: Təsdiqlənmiş məzmun və sıra
Səhifə mətni, şəkilləri və sıranı yalnız layihənin məzmun faylından götürməlidir (MUST), T-02.

#### Scenario: Oxuma sırası
- **WHEN** ziyarətçi səhifəni ekran oxuyucu ilə oxuyur
- **THEN** sıra belədir: təsvir, prototype linki, üç əsas ekran, qeyd, Role, Timeline, Platform, Seen in testing, sonra bölmələr

#### Scenario: Kartdan keçid
- **WHEN** ziyarətçi ana səhifədə «View case study» linkini açır
- **THEN** /work/memospend/ səhifəsi açılır

#### Scenario: Prototype yoxdur
- **WHEN** layihənin məzmun faylında prototype yazılmayıb
- **THEN** düymə göstərilmir

### Requirement: Ekranlar hər ölçüdə oxunur
Hər ekranın adı və izahı mətn kimi yanında olmalı, səhifə özü yana sürüşməməlidir (MUST).

#### Scenario: Telefon
- **WHEN** ekran 768 px-dən dardır
- **THEN** ekranlar yana sürüşən sıradadır, növbəti ekranın bir hissəsi görünür, Figure 2, 9 və 10-da kəsilmiş şəkillər alt-altadır

#### Scenario: Planşet və kompüter
- **WHEN** ekran 768 px və ya daha enlidir
- **THEN** ekranlar yan-yanadır, planşetdə yalnız dörd ekranlı Figure 7 yana sürüşür

#### Scenario: Klaviatura
- **WHEN** sıra sürüşür və ziyarətçi klaviatura işlədir
- **THEN** sıra seçilir və ox düymələri ilə sürüşür

#### Scenario: Böyük mətn
- **WHEN** mətn 200% böyüdülüb
- **THEN** heç nə kəsilmir və üst-üstə düşmür (A-05)

### Requirement: Design system telefonda düymə ilə açılır
Figure 11 telefonda bağlı, planşet və kompüterdə açıq olmalıdır (MUST).

#### Scenario: Açmaq və bağlamaq
- **WHEN** ziyarətçi telefonda «Show design system» düyməsini basır
- **THEN** panel açılır, düymədə «Hide design system» yazılır, vəziyyət ekran oxuyucuya bildirilir

#### Scenario: JavaScript işləmir
- **WHEN** JavaScript söndürülüb
- **THEN** panel açıqdır, düymə görünmür

### Requirement: MemoSpend rəngləri dəyişmir
Proqramın ekranları, Figure 4 və 11-in kartları gecə rejimində də açıq qalmalıdır (MUST).

#### Scenario: Gecə
- **WHEN** gecə rejimi seçilib
- **THEN** panelin fonu və izahlar gecə rənglərini alır, kartlar isə ağ qalır

### Requirement: Bölmələrə keçid
Case study-nin əvvəlində məzmun faylında `link` yazılmış bölmələrin linkləri olmalıdır (MUST).

#### Scenario: Linkə basmaq
- **WHEN** ziyarətçi «On this page» altında linkə basır
- **THEN** səhifə həmin bölməyə keçir və başlıq menyunun altında qalmır

#### Scenario: Link yazılmayıb
- **WHEN** layihənin heç bir bölməsində `link` yoxdur
- **THEN** «On this page» göstərilmir

### Requirement: Bölmə linkləri təkrarlanmır
Bir layihədə hər bölmə linkinin ünvanı fərqli olmalıdır (MUST).

#### Scenario: Eyni ünvan
- **WHEN** iki bölmənin `link` adı eyni ünvan verir və ya ünvan boşdur
- **THEN** sayt yığılmır və hansı linklər olduğunu deyir
