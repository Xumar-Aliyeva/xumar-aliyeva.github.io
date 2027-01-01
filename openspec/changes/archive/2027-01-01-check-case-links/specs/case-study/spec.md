## ADDED Requirements

### Requirement: Bölmə linkləri təkrarlanmır
Bir layihədə hər bölmə linkinin ünvanı fərqli olmalıdır (MUST).

#### Scenario: Eyni ünvan
- **WHEN** iki bölmənin `link` adı eyni ünvan verir və ya ünvan boşdur
- **THEN** sayt yığılmır və hansı linklər olduğunu deyir
