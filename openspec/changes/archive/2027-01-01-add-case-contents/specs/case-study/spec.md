## ADDED Requirements

### Requirement: Bölmələrə keçid
Case study-nin əvvəlində məzmun faylında `link` yazılmış bölmələrin linkləri olmalıdır (MUST).

#### Scenario: Linkə basmaq
- **WHEN** ziyarətçi «On this page» altında linkə basır
- **THEN** səhifə həmin bölməyə keçir və başlıq menyunun altında qalmır

#### Scenario: Link yazılmayıb
- **WHEN** layihənin heç bir bölməsində `link` yoxdur
- **THEN** «On this page» göstərilmir
