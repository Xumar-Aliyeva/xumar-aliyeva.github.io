# site-theme Specification

## Purpose

Ziyarətçi saytı gündüz və ya gecə görünüşündə oxuya bilir və seçimi yadda qalır.

## Requirements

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

### Requirement: Rejim yumşaq dəyişir
Rejim dəyişəndə rənglər yumşaq keçməli, ana səhifədə köhnə işıq batıb yenisi qalxmalıdır (MUST).

#### Scenario: Ana səhifədə gecəyə keçid
- **WHEN** ziyarətçi ana səhifədə Night seçir
- **THEN** rənglər tündləşir, günəş dalğaların arxasına batır, sonra ay qalxır

#### Scenario: Tez-tez dəyişmək
- **WHEN** ziyarətçi açarı hərəkət bitməmiş yenidən basır
- **THEN** günəş və ya ay olduğu yerdən davam edir, sonda düzgün rejim qalır

#### Scenario: Hərəkət azaldılıb
- **WHEN** cihazda hərəkəti azaltmaq seçilib
- **THEN** rejim dərhal dəyişir

#### Scenario: Geri qayıtmaq
- **WHEN** ziyarətçi başqa səhifədə rejimi dəyişib brauzerin «geri» düyməsi ilə qayıdır
- **THEN** səhifə və açar eyni, son seçilmiş rejimi göstərir
