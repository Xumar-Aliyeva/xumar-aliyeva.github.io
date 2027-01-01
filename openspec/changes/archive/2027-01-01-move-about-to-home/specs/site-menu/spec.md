# Spec Delta

## MODIFIED Requirements

### Requirement: Açıq səhifə göstərilir
Menyuda ziyarətçinin olduğu səhifənin və ya bölmənin linki qalın yazı və xətlə göstərilməli, ekran oxuyucuya da bildirilməlidir (MUST), A-09. Eyni anda yalnız bir link fərqlənir.

#### Scenario: About açıqdır
- **WHEN** ziyarətçi ana səhifədə About bölməsindədir
- **THEN** menyuda yalnız About qalın yazı və xətlə fərqlənir

#### Scenario: Bölməyə keçid
- **WHEN** ziyarətçi menyuda Work, About və ya Contact basır, ya da həmin bölməyə sürüşür
- **THEN** xətt həmin linkə keçir və menyu tərpənmir

#### Scenario: Case study
- **WHEN** ziyarətçi case study səhifəsindədir
- **THEN** menyuda Work fərqlənir
