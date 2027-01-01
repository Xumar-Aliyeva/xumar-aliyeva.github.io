# not-found-page Specification

## Purpose

Köhnə və ya səhv linklə gələn ziyarətçi nə baş verdiyini anlayır və sayta qayıda bilir.

## Requirements

### Requirement: Mövcud olmayan ünvan
Mövcud olmayan ünvanda izah və ana səhifəyə aparan düymə göstərilməli, səhifə axtarışa düşməməlidir (MUST).

#### Scenario: Səhv link
- **WHEN** ziyarətçi mövcud olmayan ünvanı açır
- **THEN** «This page doesn’t exist.» yazısı görünür və düymə ana səhifəni açır

#### Scenario: Bir günəş
- **WHEN** 404 səhifəsi açılır
- **THEN** Say hello-da ikinci günəş və ya ay göstərilmir (D-12)
