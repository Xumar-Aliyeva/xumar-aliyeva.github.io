# Spec Delta

## ADDED Requirements

### Requirement: Kartın düyməsi hər rejimdə seçilir
«View case study» düyməsi gündüz və gecə kartın fonundan və öz yazısından aydın fərqlənməlidir (MUST), A-02.

#### Scenario: Gecə
- **WHEN** gecə rejimi seçilib
- **THEN** düymə açıq, yazısı tünd rəngdədir, siçan üstündə olanda da oxunur

### Requirement: Layihə səssizcə itmir
Hər layihənin slug-u fərqli olmalı, əks halda sayt yığılmamalıdır (MUST).

#### Scenario: Eyni və ya unudulmuş slug
- **WHEN** iki layihə faylında eyni slug var, slug yoxdur və ya səhv yazılıb
- **THEN** yığılma dayanır və mesajda fayllar göstərilir
