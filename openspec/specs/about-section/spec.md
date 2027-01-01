# about-section Specification

## Purpose

Ziyarətçi dizaynerin kim olduğunu və necə işlədiyini ana səhifədə qısa mətndən öyrənir.

## Requirements

### Requirement: Haqqımda bölməsi ana səhifədədir
Ana səhifədə Selected work ilə Say hello arasında başlıq və yalnız məzmun faylındakı təsdiqlənmiş abzaslar olmalı, foto olmamalıdır (MUST), C-01. Ayrıca About səhifəsi yoxdur.

#### Scenario: Kompüter
- **WHEN** ekran 1200 px və ya daha enlidir
- **THEN** başlıq solda, abzaslar sağda durur

#### Scenario: Telefon və böyük mətn
- **WHEN** ekran 320 px-dir və ya mətn 200% böyüdülüb
- **THEN** başlıq və abzaslar alt-altadır, heç nə kəsilmir

#### Scenario: Başqa səhifədən gəlmək
- **WHEN** ziyarətçi case study səhifəsində menyudan About basır
- **THEN** ana səhifə açılır və About bölməsi görünür, başlıq menyunun altında qalmır
