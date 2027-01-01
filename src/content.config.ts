import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';
import { anchor } from './lib/anchor';

const link = z.object({ label: z.string(), url: z.string(), note: z.string().optional(), copied: z.string().optional() });
const pageSeo = z.object({ title: z.string(), description: z.string() });

const site = defineCollection({
  loader: glob({ pattern: 'site.yaml', base: './src/content' }),
  schema: z.object({
    skipLink: z.string(),
    menu: z.object({ name: z.string(), links: z.array(link) }),
    theme: z.object({ legend: z.string(), options: z.tuple([z.string(), z.string()]) }),
    home: z.object({
      title: z.string(),
      intro: z.string(),
      button: z.string(),
      buttonUrl: z.string(),
      projectsHeading: z.string(),
      cardLink: z.string(),
    }),
    about: z.object({ title: z.string(), paragraphs: z.array(z.string()) }),
    notFound: z.object({ title: z.string(), text: z.string(), button: z.string(), buttonUrl: z.string() }),
    contact: z.object({ heading: z.string(), links: z.array(link) }),
    motion: z.object({ pause: z.string(), play: z.string() }),
    analytics: z.url().optional(),
    onThisPage: z.string(),
    newTab: z.string(),
    designSystemToggle: z.object({ show: z.string(), hide: z.string() }),
    seo: z.object({
      home: pageSeo,
      notFound: z.object({ title: z.string(), noindex: z.boolean() }),
      ogImage: z.object({ src: z.string(), width: z.number(), height: z.number(), alt: z.string() }),
    }),
  }),
});

const image = z.object({
  src: z.string(),
  width: z.number(),
  height: z.number(),
  label: z.string(),
  caption: z.string(),
  alt: z.string().min(1),
  // Telefonda ayrıca kəsilmiş şəkil göstərilir
  mobileSrc: z.string().optional(),
  mobileWidth: z.number().optional(),
  mobileHeight: z.number().optional(),
});

const figure = z.object({
  id: z.string(),
  title: z.string(),
  text: z.array(z.string()),
  images: z.array(image).min(1),
  // screens: telefon ekranları, cards: enli kartlar, logos: loqo və ikonlar
  layout: z.enum(['screens', 'cards', 'logos']).default('screens'),
  diagram: z.array(z.object({
    name: z.string(),
    total: z.string(),
    parts: z.array(z.object({ label: z.string(), part: z.number(), color: z.string(), over: z.boolean().default(false) })),
    note: z.string(),
  })).optional(),
  paletteTitle: z.string().optional(),
  palette: z.array(z.object({
    name: z.string(),
    token: z.string().regex(/#[0-9A-F]{6}$/i, 'Sonda rəngin kodu olmalıdır, məsələn #0A522A'),
  })).optional(),
  typographyTitle: z.string().optional(),
  typography: z.array(z.object({
    sample: z.string(),
    style: z.string().regex(/\d+ (Regular|SemiBold|Bold)$/, 'Sonda ölçü və qalınlıq olmalıdır, məsələn «17 SemiBold»'),
  })).optional(),
  typographyNote: z.string().optional(),
});

// Səhifənin ünvanı faylın slug sətridir. İki faylda eyni slug olsa, Astro layihənin birini səssizcə atır,
// ona görə yığılma burada dayandırılır
const slugs = new Map<string, string>();
function projectSlug({ entry, data }: { entry: string; data: Record<string, unknown> }) {
  const slug = String(data.slug ?? '');
  if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(slug)) {
    throw new Error(`src/content/projects/${entry}: slug sətri yoxdur və ya səhvdir. Yalnız kiçik ingilis hərfləri, rəqəm və tire yazın, məsələn: slug: yeni-layihe`);
  }
  for (const [used, file] of slugs) if (file === entry) slugs.delete(used);
  const other = slugs.get(slug);
  if (other) {
    throw new Error(`İki layihədə eyni slug var: «${slug}» (src/content/projects/${other} və ${entry}). Yeni layihənin faylında slug sətrini dəyişin, yoxsa layihələrdən biri saytda görünməz.`);
  }
  slugs.set(slug, entry);
  return slug;
}

const projects = defineCollection({
  loader: glob({ pattern: '*.yaml', base: './src/content/projects', generateId: projectSlug }),
  schema: z.object({
    title: z.string(),
    order: z.number(), // 1 olan layihə birinci və böyük kartdadır
    description: z.string(),
    meta: z.string(),
    cardColor: z.string(),
    cardImages: z.object({
      files: z.array(z.string()).refine((files) => files.length === 1 || files.length === 3, {
        message: 'Kart üçün ya 1 şəkil, ya da 3 telefon ekranı yazın',
      }),
      alt: z.string(),
    }),
    // Buradan aşağısı case study səhifəsidir (/work/slug/)
    seo: pageSeo,
    interfaceWords: z.object({ lang: z.string(), words: z.array(z.string()) }).optional(),
    byline: z.string(),
    intro: z.string(),
    prototype: z.object({ label: z.string(), url: z.url() }).optional(),
    coreScreens: figure.optional(),
    note: z.string().optional(),
    facts: z.array(z.string().regex(/^[^:]+: /, '«Role: …» formasında yazın')),
    sections: z.array(z.object({
      heading: z.string(),
      link: z.string().optional(), // səhifənin əvvəlindəki «On this page» siyahısında qısa ad
      paragraphs: z.array(z.string()),
      list: z.array(z.string()).optional(),
      after: z.array(z.string()).optional(),
      figures: z.array(figure).default([]),
    })).superRefine((sections, context) => {
      // Eyni ünvanlı iki linkin biri səhv yerə aparardı, ona görə yığılma burada dayandırılır
      const used = new Map(['main', 'contact', ...sections.flatMap(({ figures }) => figures.map(({ id }) => id))].map((id) => [id, id]));
      for (const { link } of sections) {
        if (link === undefined) continue;
        const id = anchor(link), other = used.get(id);
        if (!id) context.addIssue({ code: 'custom', message: `link boşdur: «${link}». Hərf və ya rəqəm yazın` });
        else if (other) context.addIssue({ code: 'custom', message: `«${link}» və «${other}» linklərinin ünvanı eynidir (#${id}). Birinin adını dəyişin` });
        else used.set(id, link);
      }
    }),
  }),
});

export const collections = { site, projects };

export type CaseImage = z.infer<typeof image>;
export type CaseFigure = z.infer<typeof figure>;
