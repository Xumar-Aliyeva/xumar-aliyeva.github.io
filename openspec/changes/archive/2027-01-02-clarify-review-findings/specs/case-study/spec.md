## MODIFIED Requirements

### Requirement: Ekranlar hər ölçüdə oxunur
Hər ekranın adı və izahı mətn kimi yanında olmalı, səhifə özü yana sürüşməməlidir (MUST).

#### Scenario: Telefon
- **WHEN** ekran 768 px-dən dardır
- **THEN** ekranlar yana sürüşən sıradadır, növbəti ekranın bir hissəsi görünür, Figure 2, 9 və 10-da kəsilmiş şəkillər alt-altadır

#### Scenario: Planşet və kompüter
- **WHEN** ekran 768 px və ya daha enlidir
- **THEN** ekranlar yan-yanadır, planşetdə yalnız dörd ekranlı Figure 7 yana sürüşür

#### Scenario: Klaviatura
- **WHEN** sıra sürüşür və ziyarətçi klaviatura işlədir
- **THEN** sıra seçilir və ox düymələri ilə sürüşür

#### Scenario: Böyük mətn
- **WHEN** mətn 200% böyüdülüb
- **THEN** heç nə kəsilmir və üst-üstə düşmür (A-05)
