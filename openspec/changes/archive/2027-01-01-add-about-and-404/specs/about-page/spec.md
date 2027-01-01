# Spec Delta

## Purpose
Ziyarətçi dizaynerin kim olduğunu və necə işlədiyini qısa mətndən öyrənir.

## ADDED Requirements

### Requirement: Təsdiqlənmiş mətn
Səhifədə yalnız məzmun faylındakı təsdiqlənmiş başlıq və abzaslar olmalı, foto olmamalıdır (MUST), C-01.

#### Scenario: Kompüter
- **WHEN** ekran 1200 px və ya daha enlidir
- **THEN** başlıq solda, abzaslar sağda durur

#### Scenario: Telefon və böyük mətn
- **WHEN** ekran 320 px-dir və ya mətn 200% böyüdülüb
- **THEN** başlıq və abzaslar alt-altadır, heç nə kəsilmir
