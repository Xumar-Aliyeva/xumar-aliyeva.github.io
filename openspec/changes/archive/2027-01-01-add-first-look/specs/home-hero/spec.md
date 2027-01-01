# Spec Delta

## Purpose
Ziyarətçiyə ilk ekranda saytın kimə aid olduğunu və onun nə ilə məşğul olduğunu göstərir.

## ADDED Requirements

### Requirement: Giriş mətni dərhal oxunur
Başlıq, mətn və düymə səhifə açılan kimi oxunmalıdır (MUST), D-10.

#### Scenario: Səhifə açılır
- **WHEN** ziyarətçi ana səhifəni açır
- **THEN** təsdiqlənmiş başlıq, mətn və «See my work» görünür

#### Scenario: JavaScript işləmir
- **WHEN** brauzerdə JavaScript bağlıdır
- **THEN** mətn və mənzərə gündüz rəngində görünür, işləməyən açar göstərilmir

### Requirement: Mənzərə ekranın eninə uyğunlaşır
Dalğalar bölmənin aşağı kənarında enə uzanmalı, günəş və ay dairə qalmalıdır (MUST).

#### Scenario: Telefon, planşet və kompüter
- **WHEN** ekran 320 px-dən 2560 px-ə qədər istənilən endədir
- **THEN** üfüqi sürüşmə yoxdur, günəş dairədir və mətnin üstünə düşmür
