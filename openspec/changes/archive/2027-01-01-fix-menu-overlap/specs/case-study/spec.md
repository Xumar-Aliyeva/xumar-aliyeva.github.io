## MODIFIED Requirements

### Requirement: Təsdiqlənmiş məzmun və sıra
Səhifə mətni, şəkilləri və sıranı yalnız layihənin məzmun faylından götürməlidir (MUST), T-02.

#### Scenario: Oxuma sırası
- **WHEN** ziyarətçi səhifəni ekran oxuyucu ilə oxuyur
- **THEN** sıra belədir: təsvir, prototype linki, üç əsas ekran, qeyd, Role, Timeline, Platform, Seen in testing, sonra bölmələr

#### Scenario: Kartdan keçid
- **WHEN** ziyarətçi ana səhifədə «View case study» linkini açır
- **THEN** /work/memospend/ səhifəsi açılır

#### Scenario: Prototype yoxdur
- **WHEN** layihənin məzmun faylında prototype yazılmayıb
- **THEN** düymə göstərilmir
