# home-hero Specification

## Purpose

Ziyarətçiyə ilk ekranda saytın kimə aid olduğunu və onun nə ilə məşğul olduğunu göstərir.

## Requirements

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

### Requirement: Canlı mənzərə
Ana səhifədə günəş və ya ay bir dəfə qalxmalı, dəniz hərəkət etməli və ziyarətçi hərəkəti düymə ilə dayandıra bilməlidir (MUST), A-08.

#### Scenario: Səhifə açılır
- **WHEN** ziyarətçi ana səhifəni açır
- **THEN** mətn dərhal oxunur, günəş üfüqdən qalxır, dalğalar hərəkət edir

#### Scenario: Dayandırmaq
- **WHEN** ziyarətçi dayandırma düyməsini basır
- **THEN** dəniz dayanır, düymə davam etdirməyə çevrilir və səhifə yenilənəndə seçim qalır

#### Scenario: Hərəkət azaldılıb
- **WHEN** cihazda hərəkəti azaltmaq seçilib
- **THEN** heç nə tərpənmir, günəş yuxarıdadır, düymə görünmür (A-06)

#### Scenario: JavaScript və ya WebGL yoxdur
- **WHEN** brauzer mənzərəni çəkə bilmir
- **THEN** sadə günəş və su görünür, mətn oxunur
