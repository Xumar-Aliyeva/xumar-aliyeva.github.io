# Spec Delta

## Purpose
Ziyarətçi saytı gündüz və ya gecə görünüşündə oxuya bilir və seçimi yadda qalır.

## ADDED Requirements

### Requirement: İlk rejim cihazdan gəlir
Seçim edilməyibsə, sayt cihazın rejimində açılmalı və əvvəlcə başqa rəngdə görünməməlidir (MUST).

#### Scenario: Cihaz gecə rejimindədir
- **WHEN** ziyarətçi saytı ilk dəfə açır və cihazı gecə rejimindədir
- **THEN** səhifə birinci kadrdan gecə rəngindədir, günəşin yerində ay və ulduzlar var

### Requirement: Rejimi dəyişmək
Rejim yazılı Day / Night açarı ilə, siçan, toxunma və klaviatura ilə dəyişməli, seçim yadda qalmalıdır (MUST).

#### Scenario: Klaviatura
- **WHEN** ziyarətçi Tab ilə açara gəlib ox düyməsini basır
- **THEN** rejim dəyişir və fokus xətti görünür

#### Scenario: Seçim yadda qalır
- **WHEN** ziyarətçi Night seçib səhifəni yeniləyir
- **THEN** səhifə gecə rejimində açılır

#### Scenario: Günəşə və ya aya basmaq
- **WHEN** ziyarətçi günəşə və ya aya basır
- **THEN** rejim dəyişir
