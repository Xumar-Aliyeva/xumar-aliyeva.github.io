# Spec Delta

## Purpose
Ziyarətçi hər səhifənin sonunda dizaynerlə necə əlaqə saxlayacağını tapır.

## ADDED Requirements

### Requirement: Üç əlaqə yolu
Bölmədə email, LinkedIn və Behance linkləri olmalı, email ünvanı mətn kimi də görünməlidir (MUST), C-02.

#### Scenario: Menyudan keçid
- **WHEN** ziyarətçi menyuda Contact basır
- **THEN** Say hello görünür və başlıq menyunun altında qalmır

#### Scenario: Klaviatura
- **WHEN** ziyarətçi Tab ilə linkə gəlir
- **THEN** fokus xətti bütöv görünür, dalğa onu örtmür

#### Scenario: Böyük mətn, gecə
- **WHEN** telefonda gecə rejimində mətn 200% böyüdülür
- **THEN** başlıq ayın üstünə düşmür, email yeni sətrə keçir
