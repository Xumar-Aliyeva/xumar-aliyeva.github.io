# Spec Delta

## Purpose
Ziyarətçi hər səhifədən saytın əsas hissələrinə, klaviatura ilə isə birbaşa məzmuna keçə bilir.

## ADDED Requirements

### Requirement: Menyu səhifə boyu əlçatandır
Menyu səhifənin yuxarısında görünməli və səhifə sürüşəndə yuxarıda qalmalıdır (MUST).

#### Scenario: Səhifə sürüşür
- **WHEN** ziyarətçi səhifəni aşağı sürüşdürür
- **THEN** menyu yuxarıda qalır

#### Scenario: Alçaq ekran
- **WHEN** ekranın hündürlüyü 500 px-dən azdır
- **THEN** menyu səhifə ilə birgə sürüşür və ekranı tutmur

### Requirement: Böyük mətndə menyu kəsilmir
Mətn böyüyəndə və ya ekran dar olanda menyu linkləri yeni sətrə keçməli, başlığın üstünü örtməməlidir (MUST), A-05 və A-10.

#### Scenario: 200% mətn
- **WHEN** mətn 200% böyüdülüb və ekran 320 px-dir
- **THEN** bütün linklər görünür, üfüqi sürüşmə yoxdur, başlıq menyunun altında qalmır

### Requirement: Klaviatura ilə məzmuna keçid
Səhifənin ilk linki «Skip to content» olmalıdır (MUST), A-12.

#### Scenario: Tab düyməsi
- **WHEN** ziyarətçi səhifə açılandan sonra Tab basır
- **THEN** «Skip to content» görünür və fokus xətti var
