## ADDED Requirements

### Requirement: Menyu başqa düymələrlə üst-üstə düşmür
Səmadakı düymələr sabit menyunun altına düşəndə görünməməlidir (MUST).

#### Scenario: Work bölməsinə keçid
- **WHEN** ziyarətçi Work basır və ya səhifəni aşağı sürüşdürür
- **THEN** menyuya çatan düymə itir, yuxarı qayıdanda yenidən görünür

#### Scenario: Klaviatura
- **WHEN** ziyarətçi Shift+Tab ilə düyməyə qayıdır
- **THEN** düymə görünür və menyunun altında qalmır
