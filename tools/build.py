#!/usr/bin/env python3
"""Build the static site: renders every page in English (/), French (/fr/) and Arabic (/ar/)
from the text below and the facts in data/*.json.

Run:  python3 tools/build.py
Every page has a twin in each language. Add a page by adding it to PAGES and to each language in T.
Facts that are not confirmed yet render with a visible "to confirm" tag.
"""
import json, os, html, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ["en", "fr", "ar"]
PAGES = ["index", "about", "events", "team", "join"]

def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)

EVENTS, TEAM, SITE = load("events.json"), load("team.json"), load("site.json")
e = html.escape

# ---------------------------------------------------------------- text
T = {
 "en": {
  "dir": "ltr", "label": "EN", "arrow": "→",
  "chapter": "EAGE Student Chapter", "uni": "University of Nouakchott",
  "nav": {"index": "Home", "about": "About", "events": "Events", "team": "Team", "join": "Join us"},
  "menu": "Menu", "skip": "Skip to content", "tbc": "to confirm",
  "titles": {"index": "EAGE Student Chapter · University of Nouakchott", "about": "About the chapter", "events": "Events and field trips", "team": "Board and team", "join": "Join the chapter"},
  "desc": "The EAGE Student Chapter at the University of Nouakchott: geoscience and engineering students exploring the earth beneath the Sahara through field trips, workshops and talks.",
  "hero_eyebrow": "EAGE Student Chapter · University of Nouakchott",
  "hero_title": 'Exploring the earth beneath <span class="key">the Sahara</span>',
  "hero_lead": "We are geoscience and engineering students in Nouakchott. We learn together in the field, in the lab and with people from the energy and earth-science industry.",
  "ar_line": "نستكشف باطن الأرض تحت الصحراء",
  "cta_join": "Join the chapter", "cta_events": "See our events",
  "about_eyebrow": "Who we are",
  "about_title": 'A student community for <span class="key">earth science</span> in Mauritania',
  "about_p1": "The chapter is part of the EAGE (European Association of Geoscientists & Engineers) student network. It connects students at the University of Nouakchott with geologists, geophysicists and engineers around the world.",
  "about_p2": "Mauritania is an open-air geology textbook: the Richat Structure, the Adrar plateaus, the Taoudeni basin and an Atlantic margin with energy resources. We want students to see it, map it and understand it.",
  "about_more": "More about the chapter",
  "stats_note": "Numbers will be filled in with the chapter's real figures.",
  "events_eyebrow": "Upcoming", "events_title": 'What\'s <span class="key">next</span>',
  "events_all": "All events",
  "notice_label": "Registration", "notice_text": "Registration details and deadlines for each event will be posted here and on our social pages.",
  "act_eyebrow": "What we do", "act_title": 'Learning <span class="key">hands-on</span>',
  "acts": [
    ["green", "Field trips", "Outcrops, dunes and basins across Mauritania, from the Adrar to the Atlantic coast."],
    ["teal", "Workshops", "Software and methods training: seismic interpretation, mapping, well logs, GIS."],
    ["teal", "Talks", "Lecturers and professionals share their work, their careers and their advice."],
    ["gold", "Competitions", "Teams from the chapter take part in EAGE student competitions and challenges."],
  ],
  "partners_eyebrow": "With", "partners_title": "Partners",
  "closing_title": "Join us. Rejoignez-nous.", "closing_ar": "انضموا إلينا",
  "closing_text": "Every student curious about the earth is welcome, whatever your year or department.",
  "foot_explore": "Explore", "foot_follow": "Follow us", "foot_contact": "Contact",
  "foot_note": "A student chapter of the European Association of Geoscientists & Engineers.",
  "soon": "Link coming soon",
  # about page
  "about_page_lead": "A student chapter of the EAGE at the University of Nouakchott, open to students in geology, geophysics, petroleum, mining and environmental engineering.",
  "mission_eyebrow": "Our mission", "mission_title": 'Bring students <span class="key">closer to the field</span>',
  "mission_items": [
    ["Learn by doing", "Field trips and practical workshops come first. Lectures are where we start, not where we stop."],
    ["Open doors", "Connect students with lecturers, alumni and companies working on Mauritanian geology and energy."],
    ["Share knowledge", "Talks, reading groups and peer tutoring in English, French and Arabic."],
  ],
  "eage_eyebrow": "About EAGE", "eage_title": "Part of an international network",
  "eage_text": "EAGE, the European Association of Geoscientists & Engineers, is a professional association for geoscience and engineering. It supports student chapters at universities around the world, with events, competitions and student membership.",
  "eage_link": "Visit eage.org",
  "quote": 'Mauritania is one of the best places on earth to <span class="hl">learn geology in the field</span>.',
  "quote_by": "Quote and author to confirm",
  # events page
  "events_page_lead": "Field trips, workshops and talks planned by the chapter. Dates and places will be confirmed and posted here.",
  "past_eyebrow": "Archive", "past_title": "Past events",
  "past_text": "Photos and reports from past activities will be published here.",
  # team page
  "team_page_lead": "The students who run the chapter, and the lecturer who supports us.",
  "name_tba": "Name to announce",
  # join page
  "join_page_lead": "Membership is open to all students of the University of Nouakchott interested in the earth sciences.",
  "steps_title": "How to join",
  "steps": [
    ["Talk to us", "Come to a chapter event or write to us on our social pages."],
    ["Fill in the member form", "Your name, department and year of study. The form link will be added here."],
    ["Become an EAGE student member", "Sign up for EAGE student membership on eage.org to access student programs."],
    ["Get involved", "Join a field trip, help organise an event or run for the board."],
  ],
  "contact_title": "Contact", "contact_email": "Email", "contact_place": "Where",
  "contact_place_v": "University of Nouakchott, Nouakchott, Mauritania",
 },
 "fr": {
  "dir": "ltr", "label": "FR", "arrow": "→",
  "chapter": "Chapitre étudiant EAGE", "uni": "Université de Nouakchott",
  "nav": {"index": "Accueil", "about": "Le chapitre", "events": "Événements", "team": "Équipe", "join": "Nous rejoindre"},
  "menu": "Menu", "skip": "Aller au contenu", "tbc": "à confirmer",
  "titles": {"index": "Chapitre étudiant EAGE · Université de Nouakchott", "about": "Le chapitre", "events": "Événements et sorties de terrain", "team": "Bureau et équipe", "join": "Rejoindre le chapitre"},
  "desc": "Le chapitre étudiant EAGE de l'Université de Nouakchott : des étudiants en géosciences et en ingénierie qui explorent le sous-sol du Sahara par le terrain, les ateliers et les conférences.",
  "hero_eyebrow": "Chapitre étudiant EAGE · Université de Nouakchott",
  "hero_title": 'Explorer la terre sous <span class="key">le Sahara</span>',
  "hero_lead": "Nous sommes des étudiants en géosciences et en ingénierie à Nouakchott. Nous apprenons ensemble sur le terrain, au laboratoire et avec des professionnels de l'énergie et des sciences de la Terre.",
  "ar_line": "نستكشف باطن الأرض تحت الصحراء",
  "cta_join": "Rejoindre le chapitre", "cta_events": "Voir nos événements",
  "about_eyebrow": "Qui sommes-nous",
  "about_title": 'Une communauté étudiante pour <span class="key">les sciences de la Terre</span> en Mauritanie',
  "about_p1": "Le chapitre fait partie du réseau étudiant de l'EAGE (European Association of Geoscientists & Engineers). Il relie les étudiants de l'Université de Nouakchott à des géologues, géophysiciens et ingénieurs du monde entier.",
  "about_p2": "La Mauritanie est un manuel de géologie à ciel ouvert : la structure de Richat, les plateaux de l'Adrar, le bassin de Taoudeni et une marge atlantique riche en ressources. Nous voulons que les étudiants la voient, la cartographient et la comprennent.",
  "about_more": "En savoir plus",
  "stats_note": "Les chiffres réels du chapitre seront ajoutés.",
  "events_eyebrow": "À venir", "events_title": 'Nos <span class="key">prochains</span> rendez-vous',
  "events_all": "Tous les événements",
  "notice_label": "Inscriptions", "notice_text": "Les modalités et dates limites d'inscription de chaque événement seront publiées ici et sur nos réseaux.",
  "act_eyebrow": "Nos activités", "act_title": 'Apprendre <span class="key">par la pratique</span>',
  "acts": [
    ["green", "Sorties de terrain", "Affleurements, dunes et bassins de Mauritanie, de l'Adrar à la côte atlantique."],
    ["teal", "Ateliers", "Formations aux logiciels et méthodes : sismique, cartographie, diagraphies, SIG."],
    ["teal", "Conférences", "Enseignants et professionnels partagent leurs travaux, leurs parcours et leurs conseils."],
    ["gold", "Compétitions", "Des équipes du chapitre participent aux compétitions étudiantes de l'EAGE."],
  ],
  "partners_eyebrow": "Avec", "partners_title": "Partenaires",
  "closing_title": "Rejoignez-nous. Join us.", "closing_ar": "انضموا إلينا",
  "closing_text": "Tout étudiant curieux de la Terre est le bienvenu, quels que soient son année et son département.",
  "foot_explore": "Explorer", "foot_follow": "Nous suivre", "foot_contact": "Contact",
  "foot_note": "Un chapitre étudiant de l'European Association of Geoscientists & Engineers.",
  "soon": "Lien bientôt disponible",
  "about_page_lead": "Un chapitre étudiant de l'EAGE à l'Université de Nouakchott, ouvert aux étudiants en géologie, géophysique, pétrole, mines et génie de l'environnement.",
  "mission_eyebrow": "Notre mission", "mission_title": 'Rapprocher les étudiants <span class="key">du terrain</span>',
  "mission_items": [
    ["Apprendre en faisant", "Le terrain et les ateliers pratiques d'abord. Le cours est un point de départ, pas d'arrivée."],
    ["Ouvrir des portes", "Mettre les étudiants en contact avec enseignants, anciens et entreprises de la géologie et de l'énergie en Mauritanie."],
    ["Partager le savoir", "Conférences, groupes de lecture et tutorat entre pairs, en français, anglais et arabe."],
  ],
  "eage_eyebrow": "À propos de l'EAGE", "eage_title": "Membre d'un réseau international",
  "eage_text": "L'EAGE, European Association of Geoscientists & Engineers, est une association professionnelle des géosciences et de l'ingénierie. Elle soutient des chapitres étudiants dans des universités du monde entier, avec des événements, des compétitions et une adhésion étudiante.",
  "eage_link": "Visiter eage.org",
  "quote": 'La Mauritanie est l\'un des meilleurs endroits au monde pour <span class="hl">apprendre la géologie sur le terrain</span>.',
  "quote_by": "Citation et auteur à confirmer",
  "events_page_lead": "Sorties de terrain, ateliers et conférences prévus par le chapitre. Les dates et lieux seront confirmés et publiés ici.",
  "past_eyebrow": "Archives", "past_title": "Événements passés",
  "past_text": "Les photos et comptes rendus des activités passées seront publiés ici.",
  "team_page_lead": "Les étudiants qui font vivre le chapitre, et l'enseignant qui nous accompagne.",
  "name_tba": "Nom à annoncer",
  "join_page_lead": "L'adhésion est ouverte à tous les étudiants de l'Université de Nouakchott intéressés par les sciences de la Terre.",
  "steps_title": "Comment adhérer",
  "steps": [
    ["Parlez-nous", "Venez à un événement du chapitre ou écrivez-nous sur nos réseaux."],
    ["Remplissez le formulaire", "Nom, département et année d'études. Le lien du formulaire sera ajouté ici."],
    ["Devenez membre étudiant EAGE", "Inscrivez-vous à l'adhésion étudiante sur eage.org pour accéder aux programmes étudiants."],
    ["Impliquez-vous", "Participez à une sortie, aidez à organiser un événement ou présentez-vous au bureau."],
  ],
  "contact_title": "Contact", "contact_email": "E-mail", "contact_place": "Où",
  "contact_place_v": "Université de Nouakchott, Nouakchott, Mauritanie",
 },
 "ar": {
  "dir": "rtl", "label": "ع", "arrow": "←",
  "chapter": "الفرع الطلابي لـ EAGE", "uni": "جامعة نواكشوط",
  "nav": {"index": "الرئيسية", "about": "عن الفرع", "events": "الفعاليات", "team": "الفريق", "join": "انضم إلينا"},
  "menu": "القائمة", "skip": "انتقل إلى المحتوى", "tbc": "يُؤكَّد لاحقًا",
  "titles": {"index": "الفرع الطلابي لـ EAGE · جامعة نواكشوط", "about": "عن الفرع", "events": "الفعاليات والرحلات الميدانية", "team": "المكتب والفريق", "join": "انضم إلى الفرع"},
  "desc": "الفرع الطلابي للجمعية الأوروبية لعلماء ومهندسي الأرض (EAGE) في جامعة نواكشوط: طلاب علوم الأرض والهندسة يستكشفون باطن الصحراء عبر الرحلات الميدانية والورشات والمحاضرات.",
  "hero_eyebrow": "الفرع الطلابي لـ EAGE · جامعة نواكشوط",
  "hero_title": 'نستكشف باطن الأرض تحت <span class="key">الصحراء</span>',
  "hero_lead": "نحن طلاب علوم الأرض والهندسة في نواكشوط. نتعلّم معًا في الميدان وفي المختبر ومع أهل الاختصاص في الطاقة وعلوم الأرض.",
  "ar_line": None,
  "cta_join": "انضم إلى الفرع", "cta_events": "اطّلع على فعالياتنا",
  "about_eyebrow": "من نحن",
  "about_title": 'مجتمع طلابي <span class="key">لعلوم الأرض</span> في موريتانيا',
  "about_p1": "ينتمي الفرع إلى شبكة الطلاب في الجمعية الأوروبية لعلماء ومهندسي الأرض (EAGE)، ويربط طلاب جامعة نواكشوط بالجيولوجيين والجيوفيزيائيين والمهندسين حول العالم.",
  "about_p2": "موريتانيا كتاب جيولوجيا مفتوح: بنية الريشات، وهضاب أدرار، وحوض تاودني، وهامش أطلسي غني بالموارد. نريد أن يراها الطلاب ويرسموا خرائطها ويفهموها.",
  "about_more": "المزيد عن الفرع",
  "stats_note": "ستُضاف الأرقام الحقيقية للفرع لاحقًا.",
  "events_eyebrow": "قريبًا", "events_title": 'مواعيدنا <span class="key">القادمة</span>',
  "events_all": "كل الفعاليات",
  "notice_label": "التسجيل", "notice_text": "ستُنشر تفاصيل التسجيل ومواعيده النهائية لكل فعالية هنا وعلى صفحاتنا.",
  "act_eyebrow": "ماذا نفعل", "act_title": 'نتعلّم <span class="key">بالممارسة</span>',
  "acts": [
    ["green", "رحلات ميدانية", "مكاشف وكثبان وأحواض في أنحاء موريتانيا، من أدرار إلى الساحل الأطلسي."],
    ["teal", "ورشات", "تدريب على البرامج والمناهج: التفسير الزلزالي، الخرائط، تسجيلات الآبار، نظم المعلومات الجغرافية."],
    ["teal", "محاضرات", "أساتذة ومهنيون يشاركون أعمالهم ومساراتهم ونصائحهم."],
    ["gold", "مسابقات", "فرق من الفرع تشارك في مسابقات EAGE الطلابية."],
  ],
  "partners_eyebrow": "مع", "partners_title": "الشركاء",
  "closing_title": "Join us. Rejoignez-nous.", "closing_ar": "انضموا إلينا",
  "closing_text": "كل طالب شغوف بالأرض مرحّب به، مهما كانت سنته أو تخصصه.",
  "foot_explore": "تصفّح", "foot_follow": "تابعنا", "foot_contact": "تواصل",
  "foot_note": "فرع طلابي تابع للجمعية الأوروبية لعلماء ومهندسي الأرض.",
  "soon": "الرابط قريبًا",
  "about_page_lead": "فرع طلابي لـ EAGE في جامعة نواكشوط، مفتوح لطلاب الجيولوجيا والجيوفيزياء والبترول والمعادن والهندسة البيئية.",
  "mission_eyebrow": "مهمتنا", "mission_title": 'نقرّب الطلاب <span class="key">من الميدان</span>',
  "mission_items": [
    ["نتعلّم بالعمل", "الميدان والورشات التطبيقية أولًا. الدرس نقطة البداية لا النهاية."],
    ["نفتح الأبواب", "نربط الطلاب بالأساتذة والخريجين والشركات العاملة في جيولوجيا موريتانيا وطاقتها."],
    ["نتشارك المعرفة", "محاضرات وحلقات قراءة ودروس دعم بين الطلاب، بالعربية والفرنسية والإنجليزية."],
  ],
  "eage_eyebrow": "عن EAGE", "eage_title": "جزء من شبكة دولية",
  "eage_text": "الجمعية الأوروبية لعلماء ومهندسي الأرض (EAGE) جمعية مهنية لعلوم الأرض والهندسة، تدعم فروعًا طلابية في جامعات حول العالم بالفعاليات والمسابقات والعضوية الطلابية.",
  "eage_link": "زيارة eage.org",
  "quote": 'موريتانيا من أفضل أماكن العالم <span class="hl">لتعلّم الجيولوجيا في الميدان</span>.',
  "quote_by": "الاقتباس وصاحبه يُؤكَّدان لاحقًا",
  "events_page_lead": "رحلات ميدانية وورشات ومحاضرات يخطط لها الفرع. ستُؤكَّد المواعيد والأماكن وتُنشر هنا.",
  "past_eyebrow": "الأرشيف", "past_title": "فعاليات سابقة",
  "past_text": "ستُنشر هنا صور وتقارير الأنشطة السابقة.",
  "team_page_lead": "الطلاب الذين يديرون الفرع، والأستاذ الذي يرافقنا.",
  "name_tba": "الاسم يُعلن لاحقًا",
  "join_page_lead": "العضوية مفتوحة لكل طلاب جامعة نواكشوط المهتمين بعلوم الأرض.",
  "steps_title": "كيف تنضم",
  "steps": [
    ["تواصل معنا", "احضر إحدى فعاليات الفرع أو راسلنا على صفحاتنا."],
    ["املأ استمارة العضوية", "الاسم والتخصص والسنة الدراسية. سيُضاف رابط الاستمارة هنا."],
    ["كن عضوًا طلابيًا في EAGE", "سجّل في العضوية الطلابية على eage.org للاستفادة من البرامج الطلابية."],
    ["شارك", "انضم إلى رحلة، أو ساعد في تنظيم فعالية، أو ترشّح للمكتب."],
  ],
  "contact_title": "تواصل", "contact_email": "البريد الإلكتروني", "contact_place": "المكان",
  "contact_place_v": "جامعة نواكشوط، نواكشوط، موريتانيا",
 },
}

CAT = {"field": ("green", {"en": "Field trip", "fr": "Terrain", "ar": "رحلة ميدانية"}),
       "learn": ("teal", {"en": "Workshop", "fr": "Atelier", "ar": "ورشة"}),
       "talk": ("gold", {"en": "Talk", "fr": "Conférence", "ar": "محاضرة"})}

# ---------------------------------------------------------------- graphics
def wave(y, amp, phase, w=1440, h=200, n=3):
    """A closed path: a gentle wave at height y, filled to the bottom."""
    pts = []
    steps = 48
    for i in range(steps + 1):
        x = w * i / steps
        yy = y + amp * math.sin(2 * math.pi * (x / w) * n / 2 + phase) + amp * .35 * math.sin(2 * math.pi * x / w * 1.7 + phase * 2)
        pts.append(f"{x:.0f},{yy:.1f}")
    return "M" + " L".join(pts) + f" L{w},{h} L0,{h} Z"

def line(y, amp, phase, w=1440, n=3):
    pts = []
    for i in range(49):
        x = w * i / 48
        yy = y + amp * math.sin(2 * math.pi * (x / w) * n / 2 + phase) + amp * .35 * math.sin(2 * math.pi * x / w * 1.7 + phase * 2)
        pts.append(f"{x:.0f},{yy:.1f}")
    return "M" + " L".join(pts)

def dunes(variant="sand"):
    if variant == "navy":
        bands = [("#448F78", .3, 70, 18, .4), ("#448F78", .5, 120, 14, 1.3)]
        seis = ""
    else:
        bands = [("#2E375E", .08, 40, 16, 2.2), ("#E6C38B", 1, 80, 18, .4), ("#D6A45E", 1, 135, 14, 1.3)]
        seis = "".join(f'<path d="{line(150 + k * 9, 12, 1.3 + k * .05)}" fill="none" stroke="#2E375E" stroke-opacity=".2" stroke-width="1"/>' for k in range(5))
    paths = "".join(f'<path d="{wave(y, a, p)}" fill="{c}" fill-opacity="{o}"/>' for c, o, y, a, p in bands)
    return (f'<svg class="dunes" viewBox="0 0 1440 200" preserveAspectRatio="none" aria-hidden="true">'
            f'<g class="drift">{paths}{seis}</g></svg>')

def scene(kind):
    """Placeholder illustration for an event until real photos arrive."""
    if kind == "richat":
        rings = "".join(f'<ellipse cx="200" cy="120" rx="{150 - i * 22}" ry="{95 - i * 14}" fill="{c}" stroke="#2E375E" stroke-opacity=".15"/>'
                        for i, c in enumerate(["#D6A45E", "#E6C38B", "#D6A45E", "#E6C38B", "#C8925A", "#F3EBDD"]))
        return f'<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="250" fill="#E6C38B"/>{rings}</svg>'
    if kind == "seismic":
        traces = ""
        for i in range(26):
            x = 16 + i * 14.7
            d = "M%.1f,0" % x
            for yy in range(0, 251, 6):
                amp = 4 * math.sin(yy / 9 + i * .35) * (1.6 if 95 < yy + 10 * math.sin(i / 4) < 125 else .6)
                d += " L%.1f,%d" % (x + amp, yy)
            traces += f'<path d="{d}" fill="none" stroke="#2E375E" stroke-width="1" stroke-opacity=".55"/>'
        hz = '<path d="M0,112 C120,96 260,136 400,104" stroke="#448F78" stroke-width="3" fill="none"/><path d="M230,40 L290,250" stroke="#D01C1F" stroke-width="2" stroke-dasharray="6 4" fill="none"/>'
        return f'<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="250" fill="#fff"/>{traces}{hz}</svg>'
    # campus / default: strata layers
    layers = "".join(f'<path d="M0,{70 + i * 34} C100,{55 + i * 34} 250,{95 + i * 34} 400,{65 + i * 34} L400,250 L0,250Z" fill="{c}"/>'
                     for i, c in enumerate(["#F3EBDD", "#E6C38B", "#D6A45E", "#448F78", "#2E375E"]))
    return f'<svg viewBox="0 0 400 250" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><rect width="400" height="250" fill="#FBF7EF"/>{layers}<circle cx="320" cy="48" r="20" fill="#E9B51A"/></svg>'

# ---------------------------------------------------------------- helpers
def pick(v, lang):
    return v.get(lang, v.get("en")) if isinstance(v, dict) else v

def href(page, lang, cur_lang):
    up = "" if cur_lang == "en" else "../"
    base = up + ("" if lang == "en" else lang + "/")
    return base + ("index.html" if page == "index" else page + ".html")

def tbc(t):
    return f'<span class="tbc">{e(t["tbc"])}</span>'

def head(lang, page, t):
    up = "" if lang == "en" else "../"
    title = t["titles"][page] if page == "index" else f'{t["titles"][page]} · {t["chapter"]}'
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{href(page, l, lang)}">' for l in LANGS)
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(t["desc"])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="{up}assets/img/og.png">
<meta name="theme-color" content="#2E375E">
{alts}
<link rel="icon" type="image/png" sizes="32x32" href="{up}assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="{up}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=IBM+Plex+Mono:wght@500&family=Merriweather:ital,wght@0,400;0,700;0,900;1,400&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
'''

def header(lang, page, t):
    up = "" if lang == "en" else "../"
    links = "".join(f'<a href="{href(p, lang, lang)}"{" aria-current=\"page\"" if p == page else ""}>{e(t["nav"][p])}</a>' for p in PAGES)
    langs = "".join(f'<a href="{href(page, l, lang)}" hreflang="{l}" lang="{l}" class="{l}"{" aria-current=\"true\"" if l == lang else ""}>{T[l]["label"]}</a>' for l in LANGS)
    return f'''<header class="site-head"><div class="wrap">
<a class="brand" href="{href("index", lang, lang)}"><img src="{up}assets/img/badge-112.png" width="56" height="56" alt=""><span>{e(t["chapter"])}<small>{e(t["uni"])}</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="site-nav">{e(t["menu"])}</button>
<nav class="nav" id="site-nav" aria-label="Main">{links}<span class="langs">{langs}</span></nav>
</div></header>
<main id="main">
'''

def social_links(t):
    out = ""
    for k, v in SITE["socials"].items():
        name = k.capitalize() if k != "linkedin" else "LinkedIn"
        out += f'<li><a href="{e(v)}" rel="noopener">{name}</a></li>' if v else f'<li>{name} &nbsp;{tbc(t)}</li>'
    return out

def email_html(t):
    m = SITE.get("email")
    return f'<a href="mailto:{e(m)}">{e(m)}</a>' if m else f'chapter@… &nbsp;{tbc(t)}'

def footer(lang, t):
    up = "" if lang == "en" else "../"
    links = "".join(f'<li><a href="{href(p, lang, lang)}">{e(t["nav"][p])}</a></li>' for p in PAGES)
    return f'''</main>
<footer class="site-foot">
<div class="wrap">
<div class="cols">
<div><img src="{up}assets/img/badge-192.png" width="72" height="72" alt="{e(t["chapter"])}"><p>{e(t["foot_note"])}</p></div>
<div><h4>{e(t["foot_explore"])}</h4><ul class="list-plain">{links}</ul></div>
<div><h4>{e(t["foot_follow"])}</h4><ul class="list-plain">{social_links(t)}</ul></div>
<div><h4>{e(t["foot_contact"])}</h4><ul class="list-plain"><li>{email_html(t)}</li><li>{e(t["contact_place_v"])}</li></ul></div>
</div>
<div class="tri-lang"><span>Student Chapter · Chapitre étudiant · <span class="ar" lang="ar">الفرع الطلابي</span></span><span>© 2026 EAGE Student Chapter, University of Nouakchott</span></div>
</div>
<div class="tricolor"></div>
</footer>
<script src="{up}assets/js/site.js" defer></script>
</body>
</html>
'''

def page_hero(t, eyebrow, title, lead):
    return f'''<section class="page-hero"><div class="wrap">
<p class="eyebrow"><span class="marker"></span>{e(eyebrow)}</p>
<h1 class="display">{title}</h1>
<p class="lead">{e(lead)}</p>
</div><div class="hero-dunes">{dunes()}</div></section>'''

def event_card(ev, lang, t):
    color, cat = CAT[ev["category"]]
    alts = ""
    if lang == "en":
        alts = f'<p class="alt">{e(ev["title"]["fr"])}</p><p class="alt ar" lang="ar">{e(ev["title"]["ar"])}</p>'
    flag = "" if ev.get("verified") else " " + tbc(t)
    return f'''<article class="card event reveal">
<div class="ph">{scene(ev["scene"])}<span class="bar">{e(pick(ev["date"], lang))}</span></div>
<div class="body">
<p class="eyebrow" style="margin:0"><span class="marker {color}"></span>{e(cat[lang])}{flag}</p>
<h3>{e(pick(ev["title"], lang))}</h3>
{alts}
<p style="margin-top:8px">{e(pick(ev["summary"], lang))}</p>
<p class="where">{e(pick(ev["place"], lang))} · <span dir="ltr">{e(ev["coords"])}</span></p>
</div></article>'''

def stats(lang, t):
    items = ""
    for s in SITE["stats"]:
        n = e(str(s["value"])) if s["value"] is not None else "—"
        items += f'<div class="stat"><div class="n">{n}</div><div class="u"></div><div class="l">{e(s["label"][lang])}</div></div>'
    note = "" if all(s["value"] is not None for s in SITE["stats"]) else f'<p class="caption" style="margin-top:16px">{tbc(t)} {e(t["stats_note"])}</p>'
    return f'<div class="grid cols-3" style="margin-top:48px">{items}</div>{note}'

def partners(lang, t):
    out = ""
    for p in SITE["partners"]:
        name = e(pick(p["name"], lang))
        out += f'<a class="partner" href="{e(p["url"])}" rel="noopener">{name}</a>' if p.get("url") else f'<span class="partner">{name}</span>'
    return out

def closing(lang, t):
    return f'''<section class="closing"><div class="wrap">
<h2>{e(t["closing_title"])}<span class="ar" lang="ar">{e(t["closing_ar"])}</span></h2>
<p>{e(t["closing_text"])}</p>
<div class="btns"><a class="btn btn-reverse" href="{href("join", lang, lang)}">{e(t["cta_join"])}</a></div>
</div><div class="hero-dunes">{dunes("navy")}</div></section>'''

# ---------------------------------------------------------------- pages
def p_index(lang, t):
    up = "" if lang == "en" else "../"
    arl = f'<p class="ar-line" lang="ar">{e(t["ar_line"])}</p>' if t["ar_line"] else ""
    evs = "".join(event_card(ev, lang, t) for ev in EVENTS[:3])
    acts = "".join(f'<div class="card reveal"><p class="eyebrow" style="margin:0"><span class="marker {c}"></span>0{i+1}</p><h3>{e(h)}</h3><p>{e(p)}</p></div>' for i, (c, h, p) in enumerate(t["acts"]))
    return f'''<section class="hero"><div class="wrap">
<div>
<p class="eyebrow"><span class="marker"></span>{e(t["hero_eyebrow"])}</p>
<h1 class="display">{t["hero_title"]}</h1>
<p class="lead">{e(t["hero_lead"])}</p>{arl}
<div class="btns"><a class="btn btn-primary" href="{href("join", lang, lang)}">{e(t["cta_join"])}</a><a class="btn btn-secondary" href="{href("events", lang, lang)}">{e(t["cta_events"])}</a></div>
</div>
<img class="badge" src="{up}assets/img/badge-512.png" width="360" height="360" alt="{e(t["chapter"])} · {e(t["uni"])}">
</div><div class="hero-dunes">{dunes()}</div></section>

<section class="band-chalk"><div class="wrap">
<div class="cols-2 grid">
<div class="reveal">
<p class="eyebrow"><span class="marker"></span>{e(t["about_eyebrow"])}</p>
<h2>{t["about_title"]}</h2>
<p class="lead" style="font-size:18px">{e(t["about_p1"])}</p>
<p>{e(t["about_p2"])}</p>
<a href="{href("about", lang, lang)}">{e(t["about_more"])} {t["arrow"]}</a>
</div>
<div class="photo reveal">{scene("richat")}{tbc(t)}</div>
</div>
{stats(lang, t)}
</div></section>

<section><div class="wrap">
<div class="section-head"><p class="eyebrow"><span class="marker green"></span>{e(t["events_eyebrow"])}</p><h2>{t["events_title"]}</h2></div>
<div class="grid cols-3">{evs}</div>
<div class="notice"><p class="eyebrow">{e(t["notice_label"])}</p><span>{e(t["notice_text"])}</span></div>
<p style="margin-top:24px"><a href="{href("events", lang, lang)}">{e(t["events_all"])} {t["arrow"]}</a></p>
</div></section>

<section class="band-white"><div class="wrap">
<div class="section-head"><p class="eyebrow"><span class="marker green"></span>{e(t["act_eyebrow"])}</p><h2>{t["act_title"]}</h2></div>
<div class="grid cols-4">{acts}</div>
</div></section>

<section><div class="wrap">
<p class="eyebrow"><span class="marker"></span>{e(t["partners_eyebrow"])}</p>
<h2 style="margin-bottom:32px">{e(t["partners_title"])}</h2>
<div class="partners">{partners(lang, t)}</div>
</div></section>
{closing(lang, t)}'''

def p_about(lang, t):
    items = "".join(f'<div class="card reveal"><p class="eyebrow" style="margin:0"><span class="marker {c}"></span>0{i+1}</p><h3>{e(h)}</h3><p>{e(p)}</p></div>'
                    for i, ((h, p), c) in enumerate(zip(t["mission_items"], ["green", "teal", "gold"])))
    return f'''{page_hero(t, t["about_eyebrow"], e(t["titles"]["about"]), t["about_page_lead"])}
<section><div class="wrap">
<div class="section-head"><p class="eyebrow"><span class="marker green"></span>{e(t["mission_eyebrow"])}</p><h2>{t["mission_title"]}</h2></div>
<div class="grid cols-3">{items}</div>
</div></section>
<section class="band-chalk"><div class="wrap grid cols-2">
<div class="reveal"><p class="eyebrow"><span class="marker"></span>{e(t["eage_eyebrow"])}</p><h2>{e(t["eage_title"])}</h2>
<p class="lead" style="font-size:18px">{e(t["eage_text"])}</p><p><a href="https://eage.org" rel="noopener">{e(t["eage_link"])} {t["arrow"]}</a></p></div>
<div class="reveal"><p class="quote">{t["quote"]}</p><p class="caption">{tbc(t)} {e(t["quote_by"])}</p></div>
</div></section>
<section><div class="wrap"><div class="cols-2 grid">
<div class="reveal"><p class="eyebrow"><span class="marker"></span>{e(t["about_eyebrow"])}</p><h2>{t["about_title"]}</h2><p>{e(t["about_p1"])}</p><p>{e(t["about_p2"])}</p></div>
<div class="photo reveal">{scene("campus")}{tbc(t)}</div>
</div>{stats(lang, t)}</div></section>
{closing(lang, t)}'''

def p_events(lang, t):
    evs = "".join(event_card(ev, lang, t) for ev in EVENTS)
    return f'''{page_hero(t, t["events_eyebrow"], e(t["titles"]["events"]), t["events_page_lead"])}
<section><div class="wrap">
<div class="grid cols-3">{evs}</div>
<div class="notice"><p class="eyebrow">{e(t["notice_label"])}</p><span>{e(t["notice_text"])}</span></div>
</div></section>
<section class="band-chalk"><div class="wrap">
<p class="eyebrow"><span class="marker gold"></span>{e(t["past_eyebrow"])}</p><h2>{e(t["past_title"])}</h2>
<p class="lead">{e(t["past_text"])}</p>
</div></section>
{closing(lang, t)}'''

def p_team(lang, t):
    cards = ""
    for m in TEAM:
        name = m.get("name")
        initials = "".join(w[0] for w in name.split()[:2]).upper() if name else "?"
        nm = e(name) if name else f'{e(t["name_tba"])}'
        flag = "" if name else f'<p>{tbc(t)}</p>'
        li = f'<a href="{e(m["linkedin"])}" rel="noopener">LinkedIn</a>' if m.get("linkedin") else ""
        cards += f'<div class="card member reveal"><div class="avatar">{initials}</div><p class="role">{e(m["role"][lang])}</p><h3 style="font-size:20px;margin:0 0 8px">{nm}</h3>{flag}{li}</div>'
    return f'''{page_hero(t, t["nav"]["team"], e(t["titles"]["team"]), t["team_page_lead"])}
<section><div class="wrap"><div class="grid cols-4">{cards}</div></div></section>
{closing(lang, t)}'''

def p_join(lang, t):
    steps = "".join(f'<li class="reveal"><strong>{e(h)}</strong>{e(p)}</li>' for h, p in t["steps"])
    return f'''{page_hero(t, t["nav"]["join"], e(t["titles"]["join"]), t["join_page_lead"])}
<section><div class="wrap grid cols-2" style="align-items:start">
<div><h2 style="margin-bottom:32px">{e(t["steps_title"])}</h2><ol class="steps">{steps}</ol></div>
<div class="card"><h3 style="margin-top:0">{e(t["contact_title"])}</h3>
<dl class="contact"><dt>{e(t["contact_email"])}</dt><dd>{email_html(t)}</dd>
<dt>{e(t["contact_place"])}</dt><dd>{e(t["contact_place_v"])}</dd>
<dt>{e(t["foot_follow"])}</dt><dd><ul class="list-plain">{social_links(t)}</ul></dd></dl>
<div class="btns"><a class="btn btn-primary" href="https://eage.org" rel="noopener">{e(t["steps"][2][0])}</a></div>
</div></div></section>'''

RENDER = {"index": p_index, "about": p_about, "events": p_events, "team": p_team, "join": p_join}

def main():
    n = 0
    for lang in LANGS:
        t = T[lang]
        outdir = ROOT if lang == "en" else os.path.join(ROOT, lang)
        os.makedirs(outdir, exist_ok=True)
        for page in PAGES:
            doc = head(lang, page, t) + header(lang, page, t) + RENDER[page](lang, t) + footer(lang, t)
            with open(os.path.join(outdir, page + ".html"), "w", encoding="utf-8") as f:
                f.write(doc)
            n += 1
    print(f"built {n} pages")

if __name__ == "__main__":
    main()
