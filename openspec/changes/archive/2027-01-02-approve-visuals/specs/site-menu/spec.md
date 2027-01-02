## ADDED Requirements

### Requirement: Bölməyə keçid səhifəni yükləmir
Ziyarətçinin olduğu səhifədəki bölməyə keçid səhifəni yenidən yükləməməlidir (MUST).

#### Scenario: Kampaniya linki
- **WHEN** ziyarətçi /?utm_campaign=cv ünvanında Work, About və ya Contact basır
- **THEN** səhifə yenidən yüklənmədən həmin bölməyə keçir
