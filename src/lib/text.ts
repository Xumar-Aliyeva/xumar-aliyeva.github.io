export interface InterfaceWords { lang: string; words: string[] }
export interface TextPart { text: string; lang?: string }

/** Məbləğ cütü sətir sonunda bölünmür: «₼145.80 / ₼400». */
const keepAmounts = (text: string) => text.replace(/(₼[\d.,]+) \/ (?=₼)/g, '$1\u00a0/\u00a0');

/** Mətni hissələrə bölür: mötərizədəki azərbaycanca sözlər, məsələn (Sil), öz dilini alır. */
export function textParts(text: string, interfaceWords?: InterfaceWords): TextPart[] {
  const kept = keepAmounts(text);
  if (!interfaceWords?.words.length) return [{ text: kept }];
  const words = interfaceWords.words.map((word) => word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|');
  return kept.split(new RegExp(`(?<=\\()(${words})(?=\\))`)).filter(Boolean)
    .map((part) => (interfaceWords.words.includes(part) ? { text: part, lang: interfaceWords.lang } : { text: part }));
}
