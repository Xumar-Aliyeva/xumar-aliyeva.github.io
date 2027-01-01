# contact Specification

## Purpose

Ziyarətçi hər səhifənin sonunda dizaynerlə necə əlaqə saxlayacağını tapır.

## Requirements

### Requirement: Üç əlaqə yolu
Bölmədə email, LinkedIn və Behance linkləri olmalı, email ünvanı mətn kimi də görünməlidir (MUST), C-02.

#### Scenario: Menyudan keçid
- **WHEN** ziyarətçi menyuda Contact basır
- **THEN** Say hello görünür və başlıq menyunun altında qalmır

#### Scenario: Klaviatura
- **WHEN** ziyarətçi Tab ilə linkə gəlir
- **THEN** fokus xətti bütöv görünür, dalğa onu örtmür

#### Scenario: Böyük mətn, gecə
- **WHEN** telefonda gecə rejimində mətn 200% böyüdülür
- **THEN** başlıq ayın üstünə düşmür, email yeni sətrə keçir

### Requirement: Say hello mənzərəsi
Bölmənin yuxarısında səma, günəş və ya ay, dəniz, aşağısında tünd, sakit suyun üstündə üç link olmalıdır (MUST).

#### Scenario: Oxunma
- **WHEN** ziyarətçi bölməni gündüz və ya gecə rejimində görür
- **THEN** linklər bir rəngli tünd suyun üstündədir, dalğalar yazının arxasına keçmir

#### Scenario: 404
- **WHEN** ziyarətçi 404 səhifəsindədir
- **THEN** Say hello-da günəş və ay yoxdur (D-12)

### Requirement: Dəniz linkə cavab verir
Siçan və ya klaviatura linkə gələndə dəniz hərəkət etməli, çəkiləndə dayanmalıdır, yazı və ox yerində qalmalıdır (MUST).

#### Scenario: Siçan və klaviatura
- **WHEN** ziyarətçi siçanla və ya Tab ilə linkə gəlir
- **THEN** dəniz canlanır, linkdən çıxanda dayanır

#### Scenario: Telefon və planşet
- **WHEN** toxunma ekranında Say hello görünür və ya ziyarətçi linkə toxunur
- **THEN** dəniz 5 saniyədən qısa müddət dalğalanır və yavaşca dayanır (A-08)

#### Scenario: Azaldılmış hərəkət
- **WHEN** cihazda hərəkəti azaltmaq seçilib
- **THEN** dəniz sakit qalır (A-06)

### Requirement: Email linki həmişə cavab verir
Email linkinə basanda poçt proqramı açılmalı, ünvan kopyalanmalı və bu, ekranda və ekran oxuyucuda bildirilməlidir (MUST).

#### Scenario: Poçt proqramı yoxdur
- **WHEN** ziyarətçinin kompüterində poçt proqramı qurulmayıb və o, Email me basır
- **THEN** ünvan kopyalanır və «Email address copied» mesajı görünür

### Requirement: Xarici linklər yeni vərəqdə
Başqa sayta gedən link yeni vərəqdə açılmalı və ekran oxuyucu bunu əvvəlcədən deməlidir (MUST).

#### Scenario: LinkedIn, Behance, prototype
- **WHEN** ziyarətçi başqa sayta gedən linkə basır
- **THEN** sayt yeni vərəqdə açılır, portfolio öz yerində qalır

#### Scenario: Email və daxili link
- **WHEN** ziyarətçi Email me və ya menyu linkinə basır
- **THEN** yeni vərəq açılmır
