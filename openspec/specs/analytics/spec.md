# analytics Specification

## Purpose

TBD - created by archiving change add-analytics. Update Purpose after archive.

## Requirements

### Requirement: Ziyarətlər cookie olmadan sayılır
Hər səhifənin açılması sayılmalı, ziyarətçinin cihazında cookie saxlanmamalıdır (MUST).

#### Scenario: Səhifə açılır
- **WHEN** ziyarətçi açıq saytda səhifəni açır
- **THEN** bir ziyarət sayılır, sayt razılıq soruşmur

#### Scenario: Xidmət bağlıdır
- **WHEN** brauzer və ya şəbəkə sayğacı bloklayır
- **THEN** sayt əvvəlki kimi işləyir

### Requirement: Əsas kliklər sayılır
LinkedIn, Behance, Email və prototype linklərinə basmaq ayrıca sayılmalıdır (MUST).

#### Scenario: Klik
- **WHEN** ziyarətçi bu linklərdən birinə basır
- **THEN** link əvvəlki kimi açılır və klik öz adı ilə sayılır
