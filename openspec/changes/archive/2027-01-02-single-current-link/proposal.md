# Proposal

## Why
Case study-də Contact-a çatanda ekranda bir link seçilirdi, amma ekran oxuyucu üçün Work də cari qalırdı. Ana səhifədə ad və bölmə eyni vaxtda cari idi (kənar rəy, WEB-01).

## What Changes
- `aria-current` eyni anda yalnız bir linkdədir və ekrandakı seçimlə eynidir.
- README analitikanın nə topladığını dəqiq yazır (WEB-03).

## Capabilities
### Modified Capabilities
- `site-menu`: ekran oxuyucuya bir cari link bildirilir

## Impact
src/lib/menu.ts, README.md. Görünüş dəyişmir.
