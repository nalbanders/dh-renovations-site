#!/usr/bin/env python3
"""DH Renovations static site generator. Stdlib only.
Run from the project folder:  python3 build.py
Writes index.html (English) and es/index.html (Spanish) from template.html.
All copy lives in T below: change BOTH languages in the same edit."""
import html, json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_URL = ""  # e.g. "https://dhrenovationsmiami.com" once the domain exists; enables canonical + hreflang
PHONE = "+17864394194"

WA_SVG = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2a9.9 9.9 0 0 0-8.5 15L2 22l5.2-1.5A9.9 9.9 0 1 0 12.04 2Zm0 1.8a8.1 8.1 0 1 1-4.2 15l-.4-.2-2.9.8.8-2.8-.2-.4a8.1 8.1 0 0 1 6.9-12.4Zm-3.3 4c-.2 0-.5 0-.7.3-.3.3-1 1-1 2.300s1 2.700 1.200 2.900c.1.2 2 3.200 5 4.300 2.400 1 2.900.8 3.400.7.500 0 1.700-.7 1.900-1.300.2-.700.2-1.200.2-1.300-.1-.2-.3-.2-.6-.4l-2-1c-.300-.1-.500-.1-.700.2l-.9 1.100c-.2.2-.3.2-.6.1-.3-.2-1.200-.5-2.300-1.400-.8-.8-1.400-1.700-1.600-2-.200-.3 0-.4.100-.6l.5-.5.3-.5c0-.2 0-.4 0-.5l-1-2.200c-.2-.5-.4-.5-.6-.5Z"/></svg>')

T = {
 "en": dict(
  title="DH Renovations | Kitchen, Bathroom & Home Remodeling in South Florida",
  meta_desc="Kitchens, bathrooms, flooring and interior remodeling across Miami-Dade, Broward and Palm Beach. 15 years in Miami. Message Yans on WhatsApp or call 786-439-4194.",
  og_locale="en_US", skip="Skip to content", nav_label="Main", lang_label="Language",
  nav_services="Services", nav_projects="Projects", nav_about="About", nav_commercial="Commercial", nav_contact="Contact",
  hero_eyebrow="Kitchens · Bathrooms · Flooring · South Florida",
  hero_h1="Build the home you&rsquo;ve always <em>dreamed of.</em>",
  hero_sub="Kitchens, bathrooms, floors and full interior remodels across South Florida, from a team that has spent 15 years getting Miami homes to look the way their owners pictured them.",
  cta_wa="WhatsApp Yans", cta_call="Call 786-439-4194",
  fact_years="years renovating homes in Miami", fact_counties="counties: Miami-Dade, Broward, Palm Beach", fact_lang="we work in English and Spanish",
  svc_eyebrow="Services", svc_h2="What we do best",
  svc1_h="Kitchens", svc1_p="Cabinets, countertops, backsplash and lighting. The room everyone ends up in, done right.",
  svc2_h="Bathrooms", svc2_p="Showers, tile, vanities and glass. From a tired bathroom to one you look forward to.",
  svc3_h="Flooring", svc3_p="Porcelain, wood-look tile and vinyl plank. Level, clean lines, wall to wall.",
  svc4_h="Framing & walls", svc4_p="Open up a space or divide one. Framing, drywall, finishing and paint.",
  svc_more="Also plumbing, paint, doors, closets and more. If it&rsquo;s inside your home, ask.",
  prj_eyebrow="Projects", prj_h2="Recent projects", prj_sub="Real homes and real photos. No stock images.",
  photo_soon="Photo coming",
  about_eyebrow="About", about_h2="Meet Yans", about_photo="Yans & family photo",
  about_p="Yans has been renovating homes in Miami for 15 years.",
  about_todo="DRAFT NOTE: Yans&rsquo;s story goes here once we&rsquo;ve gathered it from him. Nothing is invented in the meantime.",
  com_h2="Commercial projects", com_p="Retail, office or rental property? Tell us about the space and we&rsquo;ll talk scope and pricing.", com_btn="Ask about commercial work",
  ct_eyebrow="Contact", ct_h2="Tell us about your project", ct_sub="Send a few details and photos on WhatsApp and Yans will get back to you. Prefer to talk? Call.",
  f_name="Your name", f_service="What do you need?", f_city="City or neighborhood", f_msg="A few details", f_commercial="Commercial project", f_other="Something else",
  f_send="Send via WhatsApp", f_note="Opens WhatsApp with your message ready to send.",
  ftr_area="Miami-Dade · Broward · Palm Beach", mbar_call="Call", wa_aria="Chat with Yans on WhatsApp",
  js=dict(lang="en", wa_default="Hi Yans! I found DH Renovations online and I'd like a quote.",
          wa_commercial="Hi Yans! I'd like to talk about a commercial project.",
          wa_form_intro="Hi Yans! I'm {name}. I found DH Renovations online and I'd like a quote.",
          l_service="Project", l_city="Area", err_name="Please add your name."),
 ),
 "es": dict(
  title="DH Renovations | Remodelación de cocinas, baños y casas en el sur de la Florida",
  meta_desc="Cocinas, baños, pisos y remodelación de interiores en Miami-Dade, Broward y Palm Beach. 15 años en Miami. Escríbele a Yans por WhatsApp o llama al 786-439-4194.",
  og_locale="es_US", skip="Ir al contenido", nav_label="Principal", lang_label="Idioma",
  nav_services="Servicios", nav_projects="Proyectos", nav_about="Nosotros", nav_commercial="Comercial", nav_contact="Contacto",
  hero_eyebrow="Cocinas · Baños · Pisos · Sur de la Florida",
  hero_h1="Haz realidad la casa que siempre <em>soñaste.</em>",
  hero_sub="Cocinas, baños, pisos y remodelaciones de interiores en todo el sur de la Florida. Llevamos 15 años dejando las casas de Miami tal como sus dueños se las imaginaban.",
  cta_wa="Escríbele a Yans", cta_call="Llama al 786-439-4194",
  fact_years="años remodelando casas en Miami", fact_counties="condados: Miami-Dade, Broward, Palm Beach", fact_lang="te atendemos en español o inglés",
  svc_eyebrow="Servicios", svc_h2="Lo que mejor hacemos",
  svc1_h="Cocinas", svc1_p="Gabinetes, topes, backsplash e iluminación. El lugar donde todos terminan reunidos, bien hecho.",
  svc2_h="Baños", svc2_p="Duchas, losas, vanities y cristal. De un baño cansado a uno que da gusto usar.",
  svc3_h="Pisos", svc3_p="Porcelanato, losa tipo madera y vinil. Nivelado, con líneas limpias, de pared a pared.",
  svc4_h="Paredes y framing", svc4_p="Abre un espacio o divídelo. Framing, drywall, terminación y pintura.",
  svc_more="También plomería, pintura, puertas, closets y más. Si es dentro de tu casa, pregúntanos.",
  prj_eyebrow="Proyectos", prj_h2="Proyectos recientes", prj_sub="Casas reales y fotos reales. Nada de imágenes de catálogo.",
  photo_soon="Foto próximamente",
  about_eyebrow="Nosotros", about_h2="Conoce a Yans", about_photo="Foto de Yans y su familia",
  about_p="Yans lleva 15 años remodelando casas en Miami.",
  about_todo="NOTA DE BORRADOR: aquí va la historia de Yans cuando la tengamos de él. Mientras tanto no se inventa nada.",
  com_h2="Proyectos comerciales", com_p="¿Local, oficina o propiedad de alquiler? Cuéntanos del espacio y hablamos de alcance y precio.", com_btn="Pregunta por trabajos comerciales",
  ct_eyebrow="Contacto", ct_h2="Cuéntanos de tu proyecto", ct_sub="Mándanos unos detalles y fotos por WhatsApp y Yans te responde. ¿Prefieres hablar? Llámanos.",
  f_name="Tu nombre", f_service="¿Qué necesitas?", f_city="Ciudad o vecindario", f_msg="Algunos detalles", f_commercial="Proyecto comercial", f_other="Otra cosa",
  f_send="Enviar por WhatsApp", f_note="Abre WhatsApp con tu mensaje listo para enviar.",
  ftr_area="Miami-Dade · Broward · Palm Beach", mbar_call="Llamar", wa_aria="Escríbele a Yans por WhatsApp",
  js=dict(lang="es", wa_default="¡Hola Yans! Encontré DH Renovations en internet y quisiera un presupuesto.",
          wa_commercial="¡Hola Yans! Quisiera hablar de un proyecto comercial.",
          wa_form_intro="¡Hola Yans! Soy {name}. Encontré DH Renovations en internet y quisiera un presupuesto.",
          l_service="Proyecto", l_city="Zona", err_name="Por favor escribe tu nombre."),
 ),
}

def render(lang):
    t = dict(T[lang]); js = t.pop("js")
    root = "" if lang == "en" else "../"
    t.update(lang=lang, root=root, wa_svg=WA_SVG,
             home="./", en_href=root or "./", es_href=("es/" if lang == "en" else "./"),
             en_current='aria-current="true"' if lang == "en" else "",
             es_current='aria-current="true"' if lang == "es" else "")
    hero = os.path.join(HERE, "assets", "hero.jpg")
    t["hero_style"] = f' style="--hero-img:url(\'{root}assets/hero.jpg\')"' if os.path.exists(hero) else ""
    seo = []
    if SITE_URL:
        en, es = SITE_URL + "/", SITE_URL + "/es/"
        seo += [f'<link rel="canonical" href="{en if lang == "en" else es}">',
                f'<link rel="alternate" hreflang="en" href="{en}">',
                f'<link rel="alternate" hreflang="es" href="{es}">',
                f'<link rel="alternate" hreflang="x-default" href="{en}">',
                f'<meta property="og:url" content="{en if lang == "en" else es}">']
    t["seo_links"] = "\n".join(seo)
    schema = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "name": "DH Renovations",
              "telephone": PHONE, "description": html.unescape(t["meta_desc"]),
              "areaServed": ["Miami-Dade County, FL", "Broward County, FL", "Palm Beach County, FL"],
              "knowsLanguage": ["en", "es"]}
    if SITE_URL: schema["url"] = SITE_URL + "/"
    t["schema"] = json.dumps(schema, ensure_ascii=False)
    t["js_strings"] = json.dumps(js, ensure_ascii=False).replace("</", "<\\/")
    tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
    missing = set(re.findall(r"\{\{(\w+)\}\}", tpl)) - set(t)
    if missing: raise SystemExit(f"{lang}: missing strings {sorted(missing)}")
    return re.sub(r"\{\{(\w+)\}\}", lambda m: t[m.group(1)], tpl)

if set(T["en"]) != set(T["es"]) or set(T["en"]["js"]) != set(T["es"]["js"]):
    raise SystemExit("EN and ES string keys differ")
for lang, out in (("en", "index.html"), ("es", os.path.join("es", "index.html"))):
    path = os.path.join(HERE, out)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w", encoding="utf-8").write(render(lang))
    print("wrote", out)
