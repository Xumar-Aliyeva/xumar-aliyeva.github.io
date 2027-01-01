# Spec Delta

## ADDED Requirements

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
