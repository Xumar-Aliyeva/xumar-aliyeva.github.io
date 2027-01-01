# Spec Delta

## ADDED Requirements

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
