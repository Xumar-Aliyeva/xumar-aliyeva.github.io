#!/usr/bin/env python3
"""Saytın görünüşünü şəkillə müqayisə edir. Əvvəl: npm run build. check_site.py ilə eyni qovluqda olmalıdır.

1) Dizaynla (Figma-dan çıxarılan ekran şəkilləri, adları: --design QOVLUQ --names):
   python3 visual_check.py LAYİHƏ --design DİZAYN_ŞƏKİLLƏRİ --out NƏTİCƏ
   Hər ekran üçün yan-yana şəkil yaradır: dizayn | sayt | fərq. Qərar gözlə verilir, faiz yalnız istiqamətdir.
2) Təsdiqlənmiş görünüşü yadda saxlamaq, YALNIZ istifadəçi screenshot-lara baxıb təsdiqləyəndən sonra:
   python3 visual_check.py LAYİHƏ --save "2026-01-31, istifadəçi ana səhifəni təsdiqlədi" --only index --viewports 390x844 --scheme light
   Səhifə, ölçü və (temalı saytda) tema açıq yazılır: baxılmayan variant saxlanmasın. Hamısı alınmasa, heç nə dəyişmir.
3) Dəyişiklikdən sonra yadda saxlananla müqayisə:
   python3 visual_check.py LAYİHƏ --out NƏTİCƏ
   Yalnız təsdiqlənmiş səhifə, ölçü, tema və hissələr yoxlanılır. Saytdan itən səhifə «FƏRQ» sayılır.
4) Səhifə qəsdən silinibsə, təsdiqdən sonra: --forget "2026-01-31, istifadəçi silməyi təsdiqlədi" --only work/one/index
Seçim: --only SƏHİFƏ (dist/-dəki tam yol: index, work/one/index), --scheme light|dark|both, --viewports 390x844,1440x900.
Hansı şəkillərə toxunulacağını əvvəl gör: eyni əmrin sonuna --names yaz, heç nə dəyişmədən siyahını göstərir.
Bir hissə: --only index --part menyu=header (fayl adı: index-390x844--menyu.png).
Çıxış kodu: 0 = hamısı yoxlanıb, fərq yoxdur; 1 = fərq var; 2 = natamamdır və ya işləmədi.
Eyni kompüterdə müqayisə et: başqa sistemdə şriftlər fərqli çəkilir və yalançı fərq yaranır.
"""
import argparse
import base64
import json
import platform
import re
import shutil
import sys
from pathlib import Path

from check_site import Page, read_base, scroll_through, serve

VIEWPORTS = "360x800,768x1024,1440x900"  # en x hündürlük. Hündürlük 100vh olan hissələrə təsir edir
# Əvvəlki görünüşlə müqayisə ciddidir: şəkil eyni kompüterdə çəkilib. Dizaynla müqayisədə şrift fərqli çəkilir.
COLOR = {"saved": 1, "design": 24}  # rəng kanalında bundan böyük fərq (0-255) dəyişiklik sayılır, --color
LIMIT = {"saved": 0.0, "design": 0.1}  # %, bundan çox piksel dəyişibsə, fərq sayılır, --limit
STORE = "tests/visual"  # layihənin içində, git-də saxlanılır

COMPARE_JS = """async ([before, after, color]) => {
  const load = (data) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = 'data:image/png;base64,' + data; });
  const [a, b] = [await load(before), await load(after)];
  // Dizayn 2x çıxarılıbsa, saytın eninə gətirilir
  const scale = b.width / a.width, ah = Math.round(a.height * scale);
  const w = b.width, h = Math.max(ah, b.height);
  const draw = (img, height) => {
    const c = new OffscreenCanvas(w, h), x = c.getContext('2d', { willReadFrequently: true });
    x.fillStyle = '#f0f'; x.fillRect(0, 0, w, h); x.drawImage(img, 0, 0, w, height);
    return x.getImageData(0, 0, w, h);
  };
  const p = draw(a, ah), q = draw(b, b.height), out = new ImageData(w, h);
  let changed = 0, top = h, bottom = 0;
  for (let i = 0; i < p.data.length; i += 4) {
    const d = Math.max(Math.abs(p.data[i] - q.data[i]), Math.abs(p.data[i + 1] - q.data[i + 1]), Math.abs(p.data[i + 2] - q.data[i + 2]));
    const grey = 200 + (q.data[i] + q.data[i + 1] + q.data[i + 2]) / 3 * 0.2;
    if (d > color) { changed++; const y = Math.floor(i / 4 / w); top = Math.min(top, y); bottom = Math.max(bottom, y); }
    out.data.set(d > color ? [220, 0, 0, 255] : [grey, grey, grey, 255], i);
  }
  const sheet = new OffscreenCanvas(w * 3 + 40, h), x = sheet.getContext('2d');
  x.fillStyle = '#fff'; x.fillRect(0, 0, sheet.width, h);
  x.putImageData(p, 0, 0); x.putImageData(q, w + 20, 0); x.putImageData(out, w * 2 + 40, 0);
  const bytes = new Uint8Array(await (await sheet.convertToBlob({ type: 'image/png' })).arrayBuffer());
  let text = '';
  for (let i = 0; i < bytes.length; i += 32768) text += String.fromCharCode(...bytes.subarray(i, i + 32768));
  return { percent: changed / (w * h) * 100, top, bottom, before: [w, ah], after: [b.width, b.height], sheet: btoa(text) };
}"""


def shoot(browser, url, size, scheme, selector=None):
    """Eyni şəraitdə tam səhifə şəkli: şrift və şəkillər yüklənib, hərəkət dayanıb."""
    context = browser.new_context(viewport={"width": size[0], "height": size[1]}, color_scheme=scheme, reduced_motion="reduce")
    page = context.new_page()
    page.goto(url, wait_until="networkidle")
    page.evaluate("document.fonts.ready.then(() => true)")
    scroll_through(page)  # lazy şəkillər
    page.evaluate("Promise.all([...document.images].filter((i) => i.getClientRects().length).map((i) => i.decode().catch(() => 0))).then(() => window.scrollTo({top: 0, behavior: 'instant'}))")
    page.wait_for_timeout(200)
    if selector:
        data = page.locator(selector).first.screenshot(animations="disabled", timeout=5000)
    else:
        data = page.screenshot(full_page=True, animations="disabled")
    context.close()
    return data


def file_name(page, size, scheme, part):
    return f"{page}-{size}" + ("-dark" if scheme == "dark" else "") + (f"--{part}" if part else "")


def update_store(store, notes, images=None, remove=()):
    """Şəkilləri və təsdiq qeydini birlikdə yeniləyir: hazır nüsxə yan qovluqda yığılır, sonra yeri dəyişdirilir."""
    fresh, old = store.with_name(store.name + ".new"), store.with_name(store.name + ".old")
    shutil.rmtree(fresh, ignore_errors=True)
    try:
        if store.exists():
            shutil.copytree(store, fresh)
        fresh.mkdir(parents=True, exist_ok=True)
        for name in remove:
            (fresh / f"{name}.png").unlink(missing_ok=True)
        for name, data in (images or {}).items():
            target = fresh / f"{name}.png"
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        (fresh / "approved.json").write_text(json.dumps(notes, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        shutil.rmtree(old, ignore_errors=True)
        if store.exists():
            store.rename(old)
        fresh.rename(store)
    except BaseException:
        restore_store(store)
        raise
    finally:
        shutil.rmtree(fresh, ignore_errors=True)
    shutil.rmtree(old, ignore_errors=True)


def restore_store(store):
    """Əvvəlki yeniləmə yerdəyişmənin ortasında kəsilibsə, köhnə vəziyyəti qaytarır."""
    old = store.with_name(store.name + ".old")
    if old.exists() and not store.exists():
        old.rename(store)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("project", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--design", type=Path, help="dizayn şəkilləri olan qovluq")
    mode.add_argument("--save", metavar="TƏSDİQ", help="kim, nə vaxt, nəyi təsdiqləyib")
    mode.add_argument("--forget", metavar="TƏSDİQ", help="qəsdən silinən səhifənin şəkillərini sil")
    parser.add_argument("--only", action="append", help="səhifənin tam yolu, təkrarlana bilər")
    parser.add_argument("--scheme", choices=("light", "dark", "both"), help="tema, standart: both")
    parser.add_argument("--part", metavar="AD=SELEKTOR", help="səhifənin bir hissəsi")
    parser.add_argument("--out", type=Path, default=Path("visual-result"))
    parser.add_argument("--viewports", help=f"en x hündürlük, standart: {VIEWPORTS}")
    parser.add_argument("--color", type=int, help="rəng həssaslığı, 0-255, kiçik = ciddi")
    parser.add_argument("--limit", type=float, help="icazə verilən fərq, %%")
    parser.add_argument("--names", action="store_true", help="bu əmrin toxunacağı şəkillərin siyahısı, heç nə etmə")
    args = parser.parse_args()
    approval = args.save if args.save is not None else args.forget
    if approval is not None and len(approval.strip()) < 8:
        parser.error("təsdiqi yaz: kim, nə vaxt, nəyi.")
    if approval is not None and not args.only:
        parser.error("təsdiqlənən səhifəni yaz: --only SƏHİFƏ")
    if args.save is not None and not args.viewports:
        parser.error("istifadəçinin baxdığı ölçüləri yaz: --viewports 390x844,1440x900")
    if args.part and (not args.only or "=" not in args.part):
        parser.error("nümunə: --only index --part menyu=header")
    part, selector = args.part.split("=", 1) if args.part else (None, None)
    sizes = (args.viewports or VIEWPORTS).lower().split(",")
    if not all(re.fullmatch(r"\d+x\d+", size) for size in sizes):
        parser.error("--viewports nümunəsi: 390x844,1440x900")
    project = args.project.resolve()
    root = (project / "dist").resolve()
    if not root.is_dir():
        print("dist/ yoxdur: əvvəl `npm run build` işlət.")
        return 2
    files = {p: Page(p) for p in sorted(root.rglob("*.html"))}
    html = [p for p, data in files.items() if not data.refresh]
    themed = any("data-theme" in p.read_text(encoding="utf-8") or "dataset.theme" in p.read_text(encoding="utf-8") for p in html)
    pages = {p.relative_to(root).with_suffix("").as_posix(): p.relative_to(root) for p in html}
    if args.save is not None and themed and not args.scheme:
        parser.error("saytda iki tema var, istifadəçinin baxdığını yaz: --scheme light, dark və ya both")
    store = project / STORE
    restore_store(store)
    note = store / "approved.json"
    notes = json.loads(note.read_text(encoding="utf-8")) if note.exists() else {}
    approved_pages = {n["page"] for n in notes.values()}
    unknown = set(args.only or []) - set(pages) - approved_pages
    if args.save is not None or args.design:
        unknown = set(args.only or []) - set(pages)
    if unknown:
        parser.error(f"belə səhifə yoxdur: {', '.join(sorted(unknown))}. Var: {', '.join(pages)}")

    def wanted(page, size, scheme, name=None):
        return ((not args.only or page in args.only) and args.scheme in (None, "both", scheme)
                and (not args.viewports or size in sizes) and (part is None or part == name))

    against_saved = args.save is None and not args.design
    if against_saved and (notes or args.forget is not None) and not (args.names and not notes):
        jobs = {name: n for name, n in notes.items() if wanted(n["page"], n["size"], n["scheme"], n.get("part"))}
        unsaved = [page for page in pages if page not in approved_pages and (not args.only or page in args.only)]
    else:
        jobs, unsaved = {}, []
        for page in pages:
            for size in sizes:
                for scheme in ("light", "dark") if themed else ("light",):
                    if wanted(page, size, scheme, part):
                        jobs[file_name(page, size, scheme, part)] = {"page": page, "size": size, "scheme": scheme, "part": part, "selector": selector}
    if args.names:
        print("\n".join(f"{name}.png" for name in jobs))
        return 0
    if args.forget is not None:
        if not jobs:
            print("Silinəsi təsdiqlənmiş şəkil tapılmadı.")
            return 2
        update_store(store, {name: n for name, n in notes.items() if name not in jobs}, remove=jobs)
        print("\n".join(f"SİLİNDİ  {name}" for name in jobs))
        return 0
    source = args.design or store
    if args.save is None and not jobs or args.design and not any((source / f"{name}.png").exists() for name in jobs) or against_saved and not notes:
        print(f"Müqayisə üçün şəkil tapılmadı: {source}. Gözlənilən adlar: --names")
        return 2
    try:
        from playwright.sync_api import Error, sync_playwright
    except ImportError:
        print("pip install playwright && playwright install chromium")
        return 2

    kind = "design" if args.design else "saved"
    color = COLOR[kind] if args.color is None else args.color
    limit = LIMIT[kind] if args.limit is None else args.limit
    different = missing = compared = 0
    shots = {}
    try:
        with serve(root, read_base(project)) as origin, sync_playwright() as p:
            browser = p.chromium.launch()
            system = f"{platform.system()} {platform.machine()}, Chromium {browser.version}"
            judge = browser.new_page()
            judge.goto("about:blank")
            for name, job in jobs.items():
                old = source / f"{name}.png"
                if job["page"] not in pages:
                    different += 1
                    print(f"FƏRQ  {name}: təsdiqlənmiş səhifə saytda yoxdur. Qəsdən silinibsə: --forget")
                    continue
                if args.save is None and not old.exists():
                    missing += 1
                    print(f"YOXDUR  {name}: müqayisə şəkli yoxdur, yoxlanmadı")
                    continue
                size = tuple(int(n) for n in job["size"].split("x"))
                try:
                    shot = shoot(browser, f"{origin}{read_base(project)}/{pages[job['page']].as_posix()}", size, job["scheme"], job.get("selector"))
                except Error:
                    if not job.get("selector"):
                        raise
                    different += 1
                    print(f"FƏRQ  {name}: hissə səhifədə tapılmadı: {job['selector']}")
                    continue
                if args.save is not None:
                    shots[name] = shot
                    notes[name] = {**job, "approved": args.save.strip(), "system": system}
                    continue
                if not args.design and job.get("system") != system:
                    print(f"DİQQƏT  {name}: şəkil başqa sistemdə çəkilib, fərq yalançı ola bilər")
                result = judge.evaluate(COMPARE_JS, [base64.b64encode(old.read_bytes()).decode(), base64.b64encode(shot).decode(), color])
                compared += 1
                changed = result["percent"] > limit or result["before"] != result["after"]
                different += changed
                if changed or args.design:
                    sheet = args.out / f"{name}.png"
                    sheet.parent.mkdir(parents=True, exist_ok=True)
                    sheet.write_bytes(base64.b64decode(result["sheet"]))
                height = "" if result["before"] == result["after"] else f", ölçü {result['before']} → {result['after']} px"
                where = f", y {result['top']}–{result['bottom']} px" if result["percent"] else ""
                print(f"{'FƏRQ' if changed else 'EYNİ'}  {name}: {result['percent']:.3f}%{where}{height}")
            browser.close()
    except Error as error:
        print(f"YARIMÇIQ QALDI: {str(error).splitlines()[0]}" + (" Heç nə saxlanmadı." if args.save is not None else ""))
        return 2
    if args.save is not None:
        if different:
            print("Heç nə saxlanmadı.")
            return 1
        update_store(store, notes, images=shots)
        print("\n".join(f"SAXLANDI  {name}" for name in shots))
        return 0
    for page in unsaved:
        missing += 1
        print(f"YOXDUR  {page}: bu səhifənin təsdiqlənmiş görünüşü yoxdur, yoxlanmadı")
    print(f"\nMüqayisə: {compared}  Fərq: {different}  Yoxlanmadı: {missing}" + (f"  Şəkillər (əvvəlki | indiki | fərq): {args.out}" if args.out.exists() else ""))
    if different:
        return 1
    if missing or not compared:
        print("NATAMAM: bütün şəkillər yoxlanmadı, nəticə uğurlu sayılmır.")
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
