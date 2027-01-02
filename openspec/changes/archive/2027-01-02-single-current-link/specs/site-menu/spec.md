## ADDED Requirements

### Requirement: Ekran oxuyucu üçün bir cari link
Menyuda `aria-current` eyni anda ən çoxu bir linkdə olmalı və ekrandakı seçimlə üst-üstə düşməlidir (MUST).

#### Scenario: Ana səhifə
- **WHEN** ziyarətçi ana səhifənin əvvəlindədir, sonra bir bölməyə keçir
- **THEN** əvvəldə yalnız ad, bölmədə yalnız həmin bölmənin linki caridir

#### Scenario: Case study-də Contact
- **WHEN** ziyarətçi case study-də Contact-a çatır, sonra yuxarı qayıdır
- **THEN** əvvəl yalnız Contact, qayıdanda yalnız Work caridir
