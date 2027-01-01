# Spec Delta

## ADDED Requirements

### Requirement: Kart siçana cavab verir
Siçan kartın üstündə olanda ekranlar bir az qalxmalı, çəkiləndə qayıtmalıdır (MUST), D-09.

#### Scenario: Siçan
- **WHEN** ziyarətçi siçanı kartın üstünə gətirir
- **THEN** ekranlar qalxır, kartın aşağısında boşluq görünmür

#### Scenario: Toxunma ekranı
- **WHEN** cihazda siçan yoxdur
- **THEN** kart hərəkətsizdir
