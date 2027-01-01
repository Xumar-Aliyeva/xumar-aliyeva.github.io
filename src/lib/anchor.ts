/** «On this page» linkinin ünvanı: «What I’d do differently» → what-id-do-differently.
    Təkrar və boş ünvan content.config.ts-də yoxlanılır. */
const letters: Record<string, string> = { ə: 'e', ı: 'i', ö: 'o', ü: 'u', ğ: 'g', ç: 'c', ş: 's' };

export const anchor = (text: string) => text.toLowerCase().normalize('NFC')
  .replace(/[əıöüğçş]/g, (letter) => letters[letter]!)
  .replace(/[’']/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
