import json
import os
from urllib.parse import quote

from fenrir import Fenrir, Response, redirect, render_template
from fenrir.context import request
from fenrir.static import StaticFiles

WA_NUMBER = "6285717615211"
SITE_URL = os.environ.get("SITE_URL", "https://griyasehatalmubarok.com").rstrip("/")
LASTMOD = "2026-12-20"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Fenrir(
    title="Griya Sehat Al Mubarok - Terapi Holistik",
    version="1.0.0",
    template_folder=os.path.join(BASE_DIR, "templates"),
    docs_enabled=False,
)

app.mount("/static", StaticFiles(directory=os.path.join(BASE_DIR, "static")))


def url_for(path: str = "", **_) -> str:
    if path.startswith("/"):
        return path
    return "/" + path.lstrip("/")


JAMU_MENU = [
    "Jamu Pegel Linu-Asam Urat Original",
    "Hot Jahe Susu Secang",
    "Es Antioksidan Telang Susu",
    "Jamu Sakit Kepala Jamu Vertigo Original",
    "Jamu Areca Lanang Stamina Pria",
    "Jamu Areca Wedok Stamina Wanita",
    "Ramuan Secang Ultimate",
    "Es Antioksidan Telang Strawberry",
    "Jamu Sehat Lambung Original",
    "Jamu Pelangsingan",
    "Jamu Custom Flu & Batuk",
    "Es Kunyit Squash",
]


PRICE_LIST = [
    {"name": "Totok Jari", "code": "TOK-JAR", "price": "Rp 150.000"},
    {"name": "Totok Punggung", "code": "TO-PUNG", "price": "Rp 150.000"},
    {"name": "Totok Perut", "code": "TOK-PER", "price": "Rp 150.000"},
    {"name": "Totok Wajah", "code": "TOK-JAH", "price": "Rp 100.000"},
    {"name": "Totok Mrs. V", "code": "TOK-V", "price": "Rp 100.000"},
    {"name": "Bekam / Hijamah", "code": "BEKAM", "price": "Rp 150.000"},
    {"name": "Fasdhu", "code": "FASDHU", "price": "Rp 100.000"},
    {"name": "Bekam Api (Fire Cupping)", "code": "FIRE-CUPPING", "price": "Rp 150.000"},
    {"name": "Petebe Sakuro Harmoni", "code": "PSTB", "price": "Rp 200.000"},
    {"name": "Akupunktur", "code": "AKUPUNKTUR", "price": "Rp 200.000"},
]


GALLERY = [
    {"image": "foto-totok-punggung-1.jpeg", "caption": "Terapi Totok Punggung", "tall": True},
    {"image": "foto-totok-punggung-2.jpeg", "caption": "Totok Punggung Al Mubarok", "tall": False},
    {"image": "poster-totok-perut.jpeg", "caption": "Totok Perut Moksibusi", "tall": False},
    {"image": "foto-totok-punggung-3.jpeg", "caption": "Sentuhan Terapis Berpengalaman", "tall": False},
    {"image": "logo-footer.jpg", "caption": "Komunitas Totok Punggung Indonesia", "tall": False},
    {"image": "logo.jpeg", "caption": "Landong Sae Cafe Rempah", "tall": False},
    {"image": "logo.jpg", "caption": "Griya Sehat Al Mubarok", "tall": False},
    {"image": "foto-totok-punggung-1.jpeg", "caption": "Relaksasi & Kebugaran", "tall": True},
]


def _render(template_name: str, active: str, path: str = "/", breadcrumb=None, page_schema=None, **context):
    canonical = SITE_URL + (path if path.startswith("/") else "/" + path)
    if path != "/":
        canonical = canonical.rstrip("/")
    offers = [
        {
            "name": item["name"],
            "price_value": item["price"].replace("Rp", "").replace(".", "").strip(),
        }
        for item in PRICE_LIST
    ]
    return render_template(
        template_name,
        active=active,
        year=2026,
        url_for=url_for,
        site_url=SITE_URL,
        canonical=canonical,
        lastmod=LASTMOD,
        breadcrumb=breadcrumb,
        page_schema=page_schema,
        offers=offers,
        **context,
    )


FAQ_SCHEMA = {
    "@type": "FAQPage",
    "@id": SITE_URL + "/#faq",
    "mainEntity": [
        {
            "@type": "Question",
            "name": "Apa saja layanan terapi di Griya Sehat Al Mubarok?",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "Kami menyediakan terapi totok jari, totok punggung, totok perut, totok wajah, totok Mrs. V, bekam/hijamah, fasdhu, bekam api, Petebe Sakuro Harmoni, dan akupunktur untuk pria maupun wanita.",
            },
        },
        {
            "@type": "Question",
            "name": "Berapa harga terapi di Griya Sehat Al Mubarok?",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "Harga terapi mulai Rp 100.000 hingga Rp 200.000 per satu perawatan, sedangkan semua menu jamu kekinian di Landong Sae Cafe Rempah Rp 15.000.",
            },
        },
        {
            "@type": "Question",
            "name": "Bagaimana cara reservasi terapi?",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "Isi Form Reservasi di halaman Kontak atau hubungi WhatsApp 0857-1761-5211. Pesan reservasi akan langsung terkirim ke WhatsApp kami.",
            },
        },
        {
            "@type": "Question",
            "name": "Jam berapa Griya Sehat Al Mubarok buka?",
            "acceptedAnswer": {
                "@type": "Answer",
                "text": "Griya Sehat Al Mubarok buka setiap hari, Senin sampai Minggu pukul 09.00-17.00 WIB. Tersedia toilet, akses kursi roda, dan parkir. Semua layanan terapi tersedia sebagai home care (terapi ke rumah).",
            },
        },
    ],
}

GALLERY_SCHEMA = {
    "@type": "ImageGallery",
    "@id": SITE_URL + "/galeri#gallery",
    "name": "Galeri Terapi Griya Sehat Al Mubarok",
    "url": SITE_URL + "/galeri",
    "image": [SITE_URL + "/static/img/" + item["image"] for item in GALLERY],
}

SERVICES_SCHEMA = {
    "@type": "ItemList",
    "@id": SITE_URL + "/layanan#services",
    "name": "Daftar Harga Layanan Terapi Griya Sehat Al Mubarok",
    "numberOfItems": len(PRICE_LIST),
    "itemListElement": [
        {
            "@type": "ListItem",
            "position": i + 1,
            "item": {
                "@type": "Service",
                "name": item["name"],
                "provider": {"@id": SITE_URL + "#business"},
                "offers": {
                    "@type": "Offer",
                    "price": item["price"].replace("Rp", "").replace(".", "").strip(),
                    "priceCurrency": "IDR",
                },
            },
        }
        for i, item in enumerate(PRICE_LIST)
    ],
}

JAMU_SCHEMA = {
    "@type": "ItemList",
    "@id": SITE_URL + "/layanan#jamu",
    "name": "Menu Jamu Kekinian Landong Sae Cafe Rempah",
    "numberOfItems": len(JAMU_MENU),
    "itemListElement": [
        {
            "@type": "ListItem",
            "position": i + 1,
            "item": {
                "@type": "Product",
                "name": name,
                "offers": {"@type": "Offer", "price": "15000", "priceCurrency": "IDR"},
            },
        }
        for i, name in enumerate(JAMU_MENU)
    ],
}

CONTACT_SCHEMA = {
    "@type": "ContactPage",
    "@id": SITE_URL + "/kontak#contactpage",
    "name": "Kontak & Reservasi Griya Sehat Al Mubarok",
    "url": SITE_URL + "/kontak",
    "mainEntity": {"@id": SITE_URL + "#business"},
}

ABOUT_SCHEMA = {
    "@type": "AboutPage",
    "@id": SITE_URL + "/tentang#aboutpage",
    "name": "Tentang Griya Sehat Al Mubarok",
    "url": SITE_URL + "/tentang",
    "mainEntity": {"@id": SITE_URL + "#business"},
}


@app.get("/")
async def home():
    return _render("home.html", "home", path="/", prices=PRICE_LIST[:6], page_schema=FAQ_SCHEMA)


@app.get("/tentang")
async def tentang():
    return _render("tentang.html", "tentang", path="/tentang", breadcrumb={"name": "Tentang"}, page_schema=ABOUT_SCHEMA)


@app.get("/layanan")
async def layanan():
    return _render(
        "layanan.html",
        "layanan",
        path="/layanan",
        breadcrumb={"name": "Layanan"},
        prices=PRICE_LIST,
        jamu_menu=JAMU_MENU,
        page_schema=[SERVICES_SCHEMA, JAMU_SCHEMA],
    )


@app.get("/galeri")
async def galeri():
    return _render(
        "galeri.html",
        "galeri",
        path="/galeri",
        breadcrumb={"name": "Galeri"},
        items=GALLERY,
        page_schema=GALLERY_SCHEMA,
    )


@app.get("/kontak")
async def kontak():
    return _render(
        "kontak.html",
        "kontak",
        path="/kontak",
        breadcrumb={"name": "Kontak"},
        form={},
        prices=PRICE_LIST,
        page_schema=CONTACT_SCHEMA,
    )


@app.post("/kontak")
async def kontak_submit():
    form = await request.form()
    errors = []
    name = (form.get("name") or "").strip()
    phone = (form.get("phone") or "").strip()
    email = (form.get("email") or "").strip()
    service = (form.get("service") or "").strip()
    message = (form.get("message") or "").strip()
    if not name:
        errors.append("Nama wajib diisi.")
    if not phone:
        errors.append("Nomor WhatsApp wajib diisi.")
    if errors:
        return _render(
            "kontak.html",
            "kontak",
            path="/kontak",
            breadcrumb={"name": "Kontak"},
            form=form,
            errors=errors,
            prices=PRICE_LIST,
            page_schema=CONTACT_SCHEMA,
        )

    text = (
        "Halo Griya Sehat Al Mubarok, saya ingin reservasi.\n\n"
        f"Nama: {name}\n"
        f"No. WhatsApp: {phone}\n"
        f"Email: {email or '-'}\n"
        f"Layanan: {service or '-'}\n"
        f"Pesan/Jadwal: {message or '-'}"
    )
    return redirect(f"https://wa.me/{WA_NUMBER}?text={quote(text)}")


@app.get("/robots.txt")
async def robots_txt():
    body = (
        "User-agent: *\n"
        "Allow: /\n"
        "Disallow: /healthz\n"
        "\n"
        "User-agent: Google-Extended\n"
        "Allow: /\n"
        "\n"
        "User-agent: GPTBot\n"
        "Allow: /\n"
        "\n"
        "User-agent: OAI-SearchBot\n"
        "Allow: /\n"
        "\n"
        "User-agent: ClaudeBot\n"
        "Allow: /\n"
        "\n"
        "User-agent: PerplexityBot\n"
        "Allow: /\n"
        "\n"
        f"Sitemap: {SITE_URL}/sitemap.xml\n"
    )
    return Response(body=body, content_type="text/plain; charset=utf-8")


@app.get("/llms.txt")
async def llms_txt():
    services = "\n".join(
        f"- {item['name']} ({item['code']}) — {item['price']}" for item in PRICE_LIST
    )
    menu = "\n".join(f"- {name} — Rp 15.000" for name in JAMU_MENU)
    body = (
        "# Griya Sehat Al Mubarok\n\n"
        "> Rumah terapi holistik untuk pria & wanita di Tangerang — totok punggung, "
        "totok perut, bekam, fasdhu, akupunktur, dan Petebe Sakuro Harmoni, dilengkapi "
        "jamu kekinian dan Landong Sae Cafe Rempah.\n\n"
        "Griya Sehat Al Mubarok (juga dikenal sebagai Griya Totok Punggung Al Mubarok) "
        "melayani terapi holistic tradisional modern dengan terapis berpengalaman. "
        "Semua harga transparan dan reservasi langsung lewat WhatsApp. "
        "Semua layanan terapi tersedia sebagai home care (terapi ke rumah).\n\n"
        "## Halaman Penting\n\n"
        f"- [Beranda]({SITE_URL}/): layanan unggulan, harga, dan reservasi\n"
        f"- [Tentang Kami]({SITE_URL}/tentang): cerita, nilai, dan perjalanan Griya Sehat\n"
        f"- [Layanan & Harga]({SITE_URL}/layanan): kalender harga terapi dan menu jamu\n"
        f"- [Galeri]({SITE_URL}/galeri): foto terapi totok punggung & totok perut\n"
        f"- [Kontak & Reservasi]({SITE_URL}/kontak): form reservasi, WhatsApp, alamat, peta\n\n"
        "## Layanan & Harga Terapi\n\n"
        f"{services}\n\n"
        "## Menu Jamu Kekinian (Rp 15.000)\n\n"
        f"{menu}\n\n"
        "## Kontak\n\n"
        "- WhatsApp Reservasi: +6285717615211\n"
        "- WhatsApp CS: +6281299954173\n"
        "- WhatsApp CS: +6282125873056\n"
        "- WhatsApp CS: +6281998046593\n"
        "- WhatsApp CS: +6289652277197\n"
        "- Email: griyasehatalmubarok1@gmail.com\n"
        "- Alamat: Blok ED No. 03, Kelapa Dua, Jl. Dasana Indah, Bojong Nangka, Kec. Kelapa Dua, Kabupaten Tangerang, Banten 15810\n"
        "- Jam buka: Senin\u2013Minggu, 09.00\u201317.00 WIB\n"
        "- Fasilitas: toilet, akses kursi roda, parkir\n"
        "- Rating: 4,6/5 (5 ulasan di Google Maps)\n"
        "- Peta: https://www.google.com/maps?q=-6.2546131,106.5960638\n"
    )
    return Response(body=body, content_type="text/markdown; charset=utf-8")


SITEMAP_PAGES = [
    {"path": "/", "priority": "1.0", "changefreq": "weekly"},
    {"path": "/layanan", "priority": "0.9", "changefreq": "weekly"},
    {"path": "/tentang", "priority": "0.7", "changefreq": "monthly"},
    {"path": "/galeri", "priority": "0.6", "changefreq": "monthly"},
    {"path": "/kontak", "priority": "0.8", "changefreq": "monthly"},
]


@app.get("/sitemap.xml")
async def sitemap_xml():
    xml = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for page in SITEMAP_PAGES:
        loc = SITE_URL + page["path"]
        xml.append(
            "  <url>\n"
            f"    <loc>{loc}</loc>\n"
            f"    <lastmod>{LASTMOD}</lastmod>\n"
            f"    <changefreq>{page['changefreq']}</changefreq>\n"
            f"    <priority>{page['priority']}</priority>\n"
            "  </url>"
        )
    xml.append("</urlset>")
    return Response(body="\n".join(xml) + "\n", content_type="application/xml; charset=utf-8")


@app.get("/healthz")
async def healthz():
    return {"status": "ok", "app": app.title}


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, app_path="app:app")
