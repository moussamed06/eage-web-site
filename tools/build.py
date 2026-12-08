#!/usr/bin/env python3
"""Build the static site: renders every page in English (/), French (/fr/) and Arabic (/ar/)
from the text below and the facts in data/*.json.

Run:  python3 tools/build.py
Every page has a twin in each language. Add a page by adding it to PAGES and to each language in T.
Facts that are not confirmed yet (null, or "verified": false) render with a visible "to confirm" tag.
"""
import json, os, html, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scenes import card_scene, dunes_band

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ["en", "fr", "ar"]
PAGES = ["index", "about", "activities", "resources", "partners"]
LRI, PDI = "⁦", "⁩"   # keep Latin codes and number ranges in order inside Arabic text


def load(name):
    with open(os.path.join(ROOT, "data", name), encoding="utf-8") as f:
        return json.load(f)


SITE, TEAM, ACTS = load("site.json"), load("team.json"), load("activities.json")
e = html.escape

DISCLAIMER = {
    "en": "The EAGE University of Nouakchott Student Chapter is an officially recognized student organization affiliated with the European Association of Geoscientists and Engineers (EAGE).",
    "fr": "Le chapitre étudiant EAGE de l'Université de Nouakchott est une organisation étudiante officiellement reconnue, affiliée à l'European Association of Geoscientists and Engineers (EAGE).",
    "ar": "الفرع الطلابي لـ EAGE بجامعة نواكشوط منظمة طلابية معترف بها رسميًا، تابعة للجمعية الأوروبية لعلماء ومهندسي الأرض (EAGE).",
}

# ---------------------------------------------------------------- text
T = {
 "en": {
  "dir": "ltr", "label": "EN", "arrow": "→",
  "chapter": "EAGE Student Chapter", "uni": "University of Nouakchott",
  "nav": {"index": "Home", "about": "About & Board", "activities": "Activities", "resources": "Resources", "partners": "Partners & Contact"},
  "menu": "Menu", "skip": "Skip to content", "tbc": "to confirm",
  "titles": {"index": "EAGE University of Nouakchott Student Chapter (UNSC)", "about": "About the chapter and executive board", "activities": "Activities and roadmap 2026–2027", "resources": "Student resources and research", "partners": "Partners and contact"},
  "desc": "The EAGE University of Nouakchott Student Chapter (UNSC), the first EAGE student chapter in Mauritania, bridges petroleum engineering and geoscience studies with the energy industry.",
  "first": "First EAGE Student Chapter in Mauritania",
  "hero_title": 'EAGE University of Nouakchott <span class="key">Student Chapter</span> <span class="abbr">(UNSC)</span>',
  "mission": "Bridging academic excellence in Petroleum Engineering & Geosciences with the energy industry in Mauritania.",
  "cta_join": "Join Our Chapter", "cta_partner": "Partner With Us",
  "form_soon": "Membership form link coming soon",
  "stat_members": "Active members", "stat_fst": "Faculty of Sciences and Technology", "stat_code": "Official chapter code",
  "beat2": "From the dunes of Erg Akchar to the cliffs of the Adrar.",
  "beat2_sub": "Mauritania is our field. We study it from the sand to the stone.",
  "adrar_alt": "Drawing of the Adrar plateaus at dusk, with sandstone mesas, an oasis and the Kediet ej Jill mountains behind.",
  "stations": [["Erg Akchar", "Sand dunes"], ["Adrar", "Sandstone plateaus"], ["Kediet ej Jill", "915 m · highest point"]],
  "mission_eyebrow": "Our mission", "mission_title": 'From the classroom <span class="key">to the industry</span>',
  "mission_p": "We are students of the Faculty of Sciences and Technology at the University of Nouakchott. Mauritania is becoming a gas producer, and its geology runs from the dunes of the Sahara to the iron mountains of the north. We want its students ready to work on both.",
  "explore_eyebrow": "Explore", "explore_title": "Everything in four places",
  "explore": {
    "about": "Our link to EAGE, our faculty advisor and the board that runs the chapter.",
    "activities": "Joint webinars, the 2027 technical bootcamp and our flagship day at FST.",
    "resources": "Free EAGE tools for students and the research we work on.",
    "partners": "Work with us, download our brochure, or write to us.",
  },
  "closing_title": "Join us. Rejoignez-nous.", "closing_ar": "انضموا إلينا",
  "closing_text": "Every student curious about petroleum engineering and the earth sciences is welcome, whatever your year or department.",
  "foot_explore": "Explore", "foot_contact": "Contact", "foot_logos": "Logos shown with permission of their owners.",
  # about
  "about_lead": "A student chapter of the European Association of Geoscientists and Engineers, at the Faculty of Sciences and Technology of the University of Nouakchott.",
  "eage_eyebrow": "Our affiliation", "eage_title": 'Part of the <span class="key">EAGE</span> student network',
  "eage_p1": "EAGE, the European Association of Geoscientists and Engineers, is a professional association for geoscience and engineering with members around the world. It supports student chapters at universities in many countries with lectures, competitions, online learning and student membership.",
  "eage_p2": "As the first EAGE student chapter in Mauritania, we connect students in Nouakchott with that network and bring its programs to our faculty.",
  "eage_link": "Visit eage.org",
  "advisor_eyebrow": "Faculty advisor",
  "advisor_text": "Our faculty advisor guides the chapter's academic program and links it to the Faculty of Sciences and Technology.",
  "board_eyebrow": "Executive board", "board_title": 'The students who <span class="key">run the chapter</span>',
  "linkedin": "LinkedIn", "linkedin_soon": "LinkedIn to add",
  "logos_caption": "Official EAGE Student Chapter logo, shown with the University of Nouakchott (FST) logo.",
  "fst_logo_soon": "FST logo to add",
  # activities
  "acts_lead": "What the chapter is planning for the 2026–2027 academic year. Dates are confirmed here as soon as they are fixed.",
  "acts_eyebrow": "Roadmap", "modules": "Modules",
  "propose_label": "Speakers", "propose_text": "Would you like to give a webinar or teach a bootcamp module? Write to us.",
  # resources
  "res_lead": "Free EAGE benefits for student members, and the research topics our members are working on.",
  "benefits_eyebrow": "Free for EAGE student members", "benefits_title": 'Student <span class="key">benefits</span>',
  "open": "Open",
  "research_eyebrow": "Research focus", "research_title": 'What we are <span class="key">working on</span>',
  "membership_note": "Benefits come with EAGE student membership.", "membership_link": "EAGE membership and grants",
  # partners
  "partners_lead": "We want to work with the companies and institutions developing Mauritania's energy sector, and to prepare the students they will hire.",
  "why_eyebrow": "Why partner with us", "why_title": 'Meet the next <span class="key">generation</span> of Mauritanian geoscientists',
  "why": [
    ["Talks and site visits", "Share your experience with students through a talk, a webinar or a visit."],
    ["Training", "Support or co-teach a module of the 2027 technical bootcamp."],
    ["Internships", "Find motivated interns and graduates in petroleum engineering and geosciences."],
    ["Events", "Sponsor the Geoscience & Reservoir Engineering Day at FST."],
  ],
  "outreach_eyebrow": "Industry outreach", "outreach_title": "Who we are reaching out to",
  "outreach_note": "We are contacting these organisations. Listing them here does not mean they are partners of the chapter yet.",
  "brochure_title": "Chapter presentation brochure", "brochure_text": "Who we are, what we do and how to work with us, in a short PDF.",
  "brochure_btn": "Download the brochure (PDF)",
  "contact_eyebrow": "Contact", "contact_title": "Write to us",
  "contact_email": "Email", "contact_linkedin": "LinkedIn page", "contact_place": "Where",
  "contact_place_v": "Faculty of Sciences and Technology (FST), University of Nouakchott, Mauritania",
  "join_title": "Students: join the chapter", "join_text": "Membership is open to every FST student interested in petroleum engineering and the geosciences.",
 },
 "fr": {
  "dir": "ltr", "label": "FR", "arrow": "→",
  "chapter": "Chapitre étudiant EAGE", "uni": "Université de Nouakchott",
  "nav": {"index": "Accueil", "about": "Le chapitre", "activities": "Activités", "resources": "Ressources", "partners": "Partenaires & contact"},
  "menu": "Menu", "skip": "Aller au contenu", "tbc": "à confirmer",
  "titles": {"index": "Chapitre étudiant EAGE de l'Université de Nouakchott (UNSC)", "about": "Le chapitre et son bureau", "activities": "Activités et feuille de route 2026–2027", "resources": "Ressources étudiantes et recherche", "partners": "Partenaires et contact"},
  "desc": "Le chapitre étudiant EAGE de l'Université de Nouakchott (UNSC), premier chapitre étudiant EAGE en Mauritanie, relie les études en génie pétrolier et en géosciences à l'industrie de l'énergie.",
  "first": "Premier chapitre étudiant EAGE en Mauritanie",
  "hero_title": 'Chapitre étudiant EAGE de <span class="key">l\'Université de Nouakchott</span> <span class="abbr">(UNSC)</span>',
  "mission": "Relier l'excellence académique en génie pétrolier et en géosciences à l'industrie de l'énergie en Mauritanie.",
  "cta_join": "Rejoindre le chapitre", "cta_partner": "Devenir partenaire",
  "form_soon": "Lien du formulaire d'adhésion bientôt disponible",
  "stat_members": "Membres actifs", "stat_fst": "Faculté des Sciences et Techniques", "stat_code": "Code officiel du chapitre",
  "beat2": "Des dunes de l'Erg Akchar aux falaises de l'Adrar.",
  "beat2_sub": "La Mauritanie est notre terrain. Nous l'étudions du sable à la roche.",
  "adrar_alt": "Dessin des plateaux de l'Adrar au crépuscule : mesas de grès, une oasis et la Kediet ej Jill au loin.",
  "stations": [["Erg Akchar", "Dunes de sable"], ["Adrar", "Plateaux de grès"], ["Kediet ej Jill", "915 m · point culminant"]],
  "mission_eyebrow": "Notre mission", "mission_title": 'De l\'amphithéâtre <span class="key">à l\'industrie</span>',
  "mission_p": "Nous sommes étudiants à la Faculté des Sciences et Techniques de l'Université de Nouakchott. La Mauritanie devient productrice de gaz, et sa géologie va des dunes du Sahara aux montagnes de fer du nord. Nous voulons que ses étudiants soient prêts à travailler sur les deux.",
  "explore_eyebrow": "Explorer", "explore_title": "Tout en quatre rubriques",
  "explore": {
    "about": "Notre lien avec l'EAGE, notre enseignant référent et le bureau du chapitre.",
    "activities": "Webinaires conjoints, bootcamp technique 2027 et notre journée phare à la FST.",
    "resources": "Les outils gratuits de l'EAGE pour les étudiants et nos sujets de recherche.",
    "partners": "Travaillez avec nous, téléchargez notre brochure ou écrivez-nous.",
  },
  "closing_title": "Rejoignez-nous. Join us.", "closing_ar": "انضموا إلينا",
  "closing_text": "Tout étudiant intéressé par le génie pétrolier et les sciences de la Terre est le bienvenu, quels que soient son année et son département.",
  "foot_explore": "Explorer", "foot_contact": "Contact", "foot_logos": "Logos utilisés avec l'accord de leurs propriétaires.",
  "about_lead": "Un chapitre étudiant de l'European Association of Geoscientists and Engineers, à la Faculté des Sciences et Techniques de l'Université de Nouakchott.",
  "eage_eyebrow": "Notre affiliation", "eage_title": 'Membre du réseau étudiant de <span class="key">l\'EAGE</span>',
  "eage_p1": "L'EAGE, European Association of Geoscientists and Engineers, est une association professionnelle des géosciences et de l'ingénierie présente dans le monde entier. Elle soutient des chapitres étudiants dans de nombreux pays : conférences, compétitions, formation en ligne et adhésion étudiante.",
  "eage_p2": "Premier chapitre étudiant EAGE en Mauritanie, nous relions les étudiants de Nouakchott à ce réseau et apportons ses programmes à notre faculté.",
  "eage_link": "Visiter eage.org",
  "advisor_eyebrow": "Enseignant référent",
  "advisor_text": "Notre enseignant référent guide le programme académique du chapitre et fait le lien avec la Faculté des Sciences et Techniques.",
  "board_eyebrow": "Bureau exécutif", "board_title": 'Les étudiants qui <span class="key">font vivre le chapitre</span>',
  "linkedin": "LinkedIn", "linkedin_soon": "LinkedIn à ajouter",
  "logos_caption": "Logo officiel du chapitre étudiant EAGE, avec le logo de l'Université de Nouakchott (FST).",
  "fst_logo_soon": "Logo FST à ajouter",
  "acts_lead": "Ce que le chapitre prépare pour l'année universitaire 2026–2027. Les dates sont confirmées ici dès qu'elles sont fixées.",
  "acts_eyebrow": "Feuille de route", "modules": "Modules",
  "propose_label": "Intervenants", "propose_text": "Vous souhaitez animer un webinaire ou un module du bootcamp ? Écrivez-nous.",
  "res_lead": "Les avantages gratuits de l'EAGE pour les membres étudiants, et les sujets de recherche de nos membres.",
  "benefits_eyebrow": "Gratuit pour les membres étudiants EAGE", "benefits_title": 'Avantages <span class="key">étudiants</span>',
  "open": "Ouvrir",
  "research_eyebrow": "Axes de recherche", "research_title": 'Nos <span class="key">travaux</span>',
  "membership_note": "Ces avantages viennent avec l'adhésion étudiante à l'EAGE.", "membership_link": "Adhésion et bourses EAGE",
  "partners_lead": "Nous voulons travailler avec les entreprises et institutions qui développent le secteur énergétique mauritanien, et préparer les étudiants qu'elles recruteront.",
  "why_eyebrow": "Pourquoi devenir partenaire", "why_title": 'Rencontrez la prochaine <span class="key">génération</span> de géoscientifiques mauritaniens',
  "why": [
    ["Conférences et visites", "Partagez votre expérience par une conférence, un webinaire ou une visite."],
    ["Formation", "Soutenez ou co-animez un module du bootcamp technique 2027."],
    ["Stages", "Trouvez des stagiaires et diplômés motivés en génie pétrolier et géosciences."],
    ["Événements", "Parrainez la Journée des géosciences et de l'ingénierie des réservoirs à la FST."],
  ],
  "outreach_eyebrow": "Relations avec l'industrie", "outreach_title": "Les organisations que nous contactons",
  "outreach_note": "Nous sommes en contact avec ces organisations. Leur présence ici ne signifie pas qu'elles sont déjà partenaires du chapitre.",
  "brochure_title": "Brochure de présentation du chapitre", "brochure_text": "Qui nous sommes, ce que nous faisons et comment travailler avec nous, en un court PDF (en anglais).",
  "brochure_btn": "Télécharger la brochure (PDF)",
  "contact_eyebrow": "Contact", "contact_title": "Écrivez-nous",
  "contact_email": "E-mail", "contact_linkedin": "Page LinkedIn", "contact_place": "Où",
  "contact_place_v": "Faculté des Sciences et Techniques (FST), Université de Nouakchott, Mauritanie",
  "join_title": "Étudiants : rejoignez le chapitre", "join_text": "L'adhésion est ouverte à tous les étudiants de la FST intéressés par le génie pétrolier et les géosciences.",
 },
 "ar": {
  "dir": "rtl", "label": "ع", "arrow": "←",
  "chapter": "الفرع الطلابي لـ EAGE", "uni": "جامعة نواكشوط",
  "nav": {"index": "الرئيسية", "about": "الفرع والمكتب", "activities": "الأنشطة", "resources": "الموارد", "partners": "الشركاء والتواصل"},
  "menu": "القائمة", "skip": "انتقل إلى المحتوى", "tbc": "يُؤكَّد لاحقًا",
  "titles": {"index": "الفرع الطلابي لـ EAGE بجامعة نواكشوط (UNSC)", "about": "الفرع ومكتبه التنفيذي", "activities": f"الأنشطة وخارطة الطريق {LRI}2026–2027{PDI}", "resources": "موارد الطلاب والبحث", "partners": "الشركاء والتواصل"},
  "desc": "الفرع الطلابي لـ EAGE بجامعة نواكشوط (UNSC)، أول فرع طلابي لـ EAGE في موريتانيا، يربط دراسة هندسة البترول وعلوم الأرض بقطاع الطاقة.",
  "first": "أول فرع طلابي لـ EAGE في موريتانيا",
  "hero_title": 'الفرع الطلابي لـ EAGE <span class="key">بجامعة نواكشوط</span> <span class="abbr">(UNSC)</span>',
  "mission": "نربط التميّز الأكاديمي في هندسة البترول وعلوم الأرض بقطاع الطاقة في موريتانيا.",
  "cta_join": "انضم إلى الفرع", "cta_partner": "كن شريكًا لنا",
  "form_soon": "رابط استمارة العضوية قريبًا",
  "stat_members": "عضوًا نشطًا", "stat_fst": "كلية العلوم والتقنيات", "stat_code": "الرمز الرسمي للفرع",
  "beat2": "من كثبان عرق أكشار إلى جروف أدرار.",
  "beat2_sub": "موريتانيا ميداننا، ندرسها من الرمل إلى الصخر.",
  "adrar_alt": "رسم لهضاب أدرار عند الغروب: مرتفعات من الحجر الرملي وواحة، وكدية الجل في الأفق.",
  "stations": [["عرق أكشار", "كثبان رملية"], ["أدرار", "هضاب من الحجر الرملي"], ["كدية الجل", "915 م · أعلى قمة"]],
  "mission_eyebrow": "مهمتنا", "mission_title": 'من قاعة الدرس <span class="key">إلى الصناعة</span>',
  "mission_p": "نحن طلاب كلية العلوم والتقنيات بجامعة نواكشوط. موريتانيا تصبح بلدًا منتجًا للغاز، وجيولوجيتها تمتد من كثبان الصحراء إلى جبال الحديد في الشمال. نريد أن يكون طلابها مستعدين للعمل في الاثنين.",
  "explore_eyebrow": "تصفّح", "explore_title": "كل شيء في أربعة أقسام",
  "explore": {
    "about": "علاقتنا بـ EAGE، والأستاذ المشرف، والمكتب الذي يدير الفرع.",
    "activities": f"ندوات مشتركة، ومعسكر التدريب التقني {LRI}2027{PDI}، ويومنا الأبرز في الكلية.",
    "resources": "أدوات EAGE المجانية للطلاب، والمواضيع البحثية التي نعمل عليها.",
    "partners": "اعمل معنا، أو حمّل كتيّبنا، أو راسلنا.",
  },
  "closing_title": "Join us. Rejoignez-nous.", "closing_ar": "انضموا إلينا",
  "closing_text": "كل طالب مهتم بهندسة البترول وعلوم الأرض مرحّب به، مهما كانت سنته أو تخصصه.",
  "foot_explore": "تصفّح", "foot_contact": "تواصل", "foot_logos": "الشعارات معروضة بإذن أصحابها.",
  "about_lead": "فرع طلابي للجمعية الأوروبية لعلماء ومهندسي الأرض، في كلية العلوم والتقنيات بجامعة نواكشوط.",
  "eage_eyebrow": "انتماؤنا", "eage_title": 'جزء من شبكة طلاب <span class="key">EAGE</span>',
  "eage_p1": "الجمعية الأوروبية لعلماء ومهندسي الأرض (EAGE) جمعية مهنية لعلوم الأرض والهندسة لها أعضاء في أنحاء العالم، وتدعم فروعًا طلابية في جامعات بلدان كثيرة بالمحاضرات والمسابقات والتعلّم عبر الإنترنت والعضوية الطلابية.",
  "eage_p2": "بصفتنا أول فرع طلابي لـ EAGE في موريتانيا، نربط طلاب نواكشوط بهذه الشبكة وننقل برامجها إلى كليتنا.",
  "eage_link": "زيارة eage.org",
  "advisor_eyebrow": "الأستاذ المشرف",
  "advisor_text": "يوجّه الأستاذ المشرف البرنامج الأكاديمي للفرع ويربطه بكلية العلوم والتقنيات.",
  "board_eyebrow": "المكتب التنفيذي", "board_title": 'الطلاب الذين <span class="key">يديرون الفرع</span>',
  "linkedin": "LinkedIn", "linkedin_soon": "رابط LinkedIn لاحقًا",
  "logos_caption": "الشعار الرسمي للفرع الطلابي لـ EAGE مع شعار جامعة نواكشوط (كلية العلوم والتقنيات).",
  "fst_logo_soon": "شعار الكلية لاحقًا",
  "acts_lead": f"ما يخطط له الفرع للسنة الجامعية {LRI}2026–2027{PDI}. تُؤكَّد المواعيد هنا فور تحديدها.",
  "acts_eyebrow": "خارطة الطريق", "modules": "الوحدات",
  "propose_label": "المتحدثون", "propose_text": "هل تودّ تقديم ندوة أو تدريس وحدة في المعسكر التدريبي؟ راسلنا.",
  "res_lead": "مزايا EAGE المجانية للأعضاء الطلاب، والمواضيع البحثية التي يعمل عليها أعضاؤنا.",
  "benefits_eyebrow": "مجانًا لأعضاء EAGE الطلاب", "benefits_title": 'مزايا <span class="key">الطلاب</span>',
  "open": "افتح",
  "research_eyebrow": "محاور البحث", "research_title": 'ما <span class="key">نعمل عليه</span>',
  "membership_note": "تأتي هذه المزايا مع العضوية الطلابية في EAGE.", "membership_link": "العضوية والمنح في EAGE",
  "partners_lead": "نريد العمل مع الشركات والمؤسسات التي تطوّر قطاع الطاقة في موريتانيا، وإعداد الطلاب الذين ستوظفهم.",
  "why_eyebrow": "لماذا تشاركنا", "why_title": 'تعرّف على <span class="key">الجيل القادم</span> من علماء الأرض الموريتانيين',
  "why": [
    ["محاضرات وزيارات", "شارك خبرتك مع الطلاب عبر محاضرة أو ندوة أو زيارة."],
    ["التدريب", f"ادعم أو شارك في تدريس وحدة من معسكر التدريب التقني {LRI}2027{PDI}."],
    ["التدريب الميداني", "اعثر على متدربين وخريجين متحمسين في هندسة البترول وعلوم الأرض."],
    ["الفعاليات", "ارعَ يوم علوم الأرض وهندسة المكامن في الكلية."],
  ],
  "outreach_eyebrow": "التواصل مع الصناعة", "outreach_title": "الجهات التي نتواصل معها",
  "outreach_note": "نحن على تواصل مع هذه الجهات، وذكرها هنا لا يعني أنها أصبحت شريكة للفرع بعد.",
  "brochure_title": "كتيّب تعريفي بالفرع", "brochure_text": "من نحن، وماذا نفعل، وكيف تعمل معنا، في ملف PDF قصير (بالإنجليزية).",
  "brochure_btn": "تحميل الكتيّب (PDF)",
  "contact_eyebrow": "تواصل", "contact_title": "راسلنا",
  "contact_email": "البريد الإلكتروني", "contact_linkedin": "صفحة LinkedIn", "contact_place": "المكان",
  "contact_place_v": "كلية العلوم والتقنيات، جامعة نواكشوط، موريتانيا",
  "join_title": "الطلاب: انضموا إلى الفرع", "join_text": "العضوية مفتوحة لكل طلاب الكلية المهتمين بهندسة البترول وعلوم الأرض.",
 },
}


# ---------------------------------------------------------------- helpers
def pick(v, lang):
    return v.get(lang, v.get("en")) if isinstance(v, dict) else v


def up(lang):
    return "" if lang == "en" else "../"


def href(page, lang, cur_lang, anchor=""):
    base = up(cur_lang) + ("" if lang == "en" else lang + "/")
    return base + ("index.html" if page == "index" else page + ".html") + anchor


def tbc(t):
    return f'<span class="tbc">{e(t["tbc"])}</span>'


def ltr(s, lang):
    return f"{LRI}{s}{PDI}" if lang == "ar" else s


def head(lang, page, t):
    u = up(lang)
    title = t["titles"][page] if page == "index" else f'{t["titles"][page]} · UNSC'
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{href(page, l, lang)}">' for l in LANGS)
    sc_css = f'<link rel="stylesheet" href="{u}assets/sc/scrollcraft.css">\n' if page == "index" else ""
    return f'''<!DOCTYPE html>
<html lang="{lang}" dir="{t["dir"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(t["desc"])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:image" content="{u}assets/img/og.png">
<meta name="theme-color" content="#2E375E">
{alts}
<link rel="icon" type="image/png" sizes="32x32" href="{u}assets/img/favicon-32.png">
<link rel="apple-touch-icon" href="{u}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=IBM+Plex+Mono:wght@500&family=Merriweather:ital,wght@0,400;0,700;0,900;1,400&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
{sc_css}<link rel="stylesheet" href="{u}assets/css/site.css">
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>
'''


def header(lang, page, t):
    u = up(lang)
    links = "".join(f'<a href="{href(p, lang, lang)}"{" aria-current=\"page\"" if p == page else ""}>{e(t["nav"][p])}</a>' for p in PAGES)
    langs = "".join(f'<a href="{href(page, l, lang)}" hreflang="{l}" lang="{l}" class="{l}"{" aria-current=\"true\"" if l == lang else ""}>{T[l]["label"]}</a>' for l in LANGS)
    return f'''<header class="site-head"><div class="wrap">
<a class="brand" href="{href("index", lang, lang)}"><img src="{u}assets/img/logo-official-112.png" width="52" height="52" alt="EAGE Student Chapter, University of Nouakchott"><span>{e(t["chapter"])}<small>{e(t["uni"])}</small></span></a>
<button class="menu-btn" aria-expanded="false" aria-controls="site-nav">{e(t["menu"])}</button>
<nav class="nav" id="site-nav" aria-label="Main">{links}<span class="langs">{langs}</span></nav>
</div></header>
<main id="main">
'''


def email_html():
    m = SITE["email"]
    return f'<a href="mailto:{e(m)}">{e(m)}</a>'


def linkedin_page(t):
    v = SITE.get("linkedin_page")
    return f'<a href="{e(v)}" rel="noopener">LinkedIn</a>' if v else f'LinkedIn &nbsp;{tbc(t)}'


def logo_pair(lang, t, size=96):
    u = up(lang)
    fst = SITE.get("fst_logo")
    fst_html = (f'<img src="{u}{e(fst)}" width="{size}" height="{size}" alt="University of Nouakchott logo">' if fst
                else f'<span class="logo-slot" style="width:{size}px;height:{size}px">FST<small>{e(t["fst_logo_soon"])}</small></span>')
    return (f'<div class="logo-pair"><img src="{u}assets/img/logo-official-192.png" width="{size}" height="{size}" '
            f'alt="Official logo of the EAGE Student Chapter, University of Nouakchott">{fst_html}</div>')


def footer(lang, t, page=""):
    sc_js = (f'<script src="{up(lang)}assets/sc/scrollcraft.js"></script>\n<script>ScrollCraft.mount(document.body);</script>\n'
             if page == "index" else "")
    links = "".join(f'<li><a href="{href(p, lang, lang)}">{e(t["nav"][p])}</a></li>' for p in PAGES)
    return f'''</main>
<footer class="site-foot">
<div class="wrap">
<div class="cols">
<div>{logo_pair(lang, t, 72)}<p>{e(t["first"])}.</p></div>
<div><h4>{e(t["foot_explore"])}</h4><ul class="list-plain">{links}</ul></div>
<div><h4>{e(t["foot_contact"])}</h4><ul class="list-plain"><li>{email_html()}</li><li>{linkedin_page(t)}</li><li>{e(t["contact_place_v"])}</li></ul></div>
</div>
<p class="disclaimer">{e(DISCLAIMER[lang])}</p>
<div class="tri-lang"><span>Student Chapter · Chapitre étudiant · <span class="ar" lang="ar">الفرع الطلابي</span></span><span>© 2026 EAGE University of Nouakchott Student Chapter (UNSC)</span></div>
</div>
<div class="tricolor"></div>
</footer>
{sc_js}<script src="{up(lang)}assets/js/site.js" defer></script>
</body>
</html>
'''


def page_hero(t, eyebrow, title, lead):
    return f'''<section class="page-hero"><div class="wrap">
<p class="eyebrow"><span class="marker"></span>{e(eyebrow)}</p>
<h1 class="display">{title}</h1>
<p class="lead">{e(lead)}</p>
</div><div class="hero-dunes">{dunes_band()}</div></section>'''


def join_btn(lang, t, cls="btn-primary"):
    form = SITE.get("join_form")
    if form:
        return f'<a class="btn {cls}" href="{e(form)}" rel="noopener" target="_blank">{e(t["cta_join"])}</a>'
    return f'<a class="btn {cls}" href="{href("partners", lang, lang, "#join")}">{e(t["cta_join"])}</a>'


def closing(lang, t):
    return f'''<section class="closing"><div class="wrap">
<h2>{e(t["closing_title"])}<span class="ar" lang="ar">{e(t["closing_ar"])}</span></h2>
<p>{e(t["closing_text"])}</p>
<div class="btns">{join_btn(lang, t, "btn-reverse")}<a class="btn btn-ghost" href="{href("partners", lang, lang, "#contact")}">{e(t["cta_partner"])}</a></div>
</div><div class="hero-dunes">{dunes_band("navy")}</div></section>'''


def initials(name):
    words = [w for w in name.replace(".", "").split() if w[0].isupper() and w.lower() not in ("prof",)]
    return "".join(w[0] for w in words[:2]).upper()


# ---------------------------------------------------------------- pages
def p_index(lang, t):
    cards = "".join(f'''<a class="card explore reveal" href="{href(p, lang, lang)}"><p class="eyebrow" style="margin:0"><span class="marker {c}"></span>0{i + 2}</p>
<h3>{e(t["nav"][p])}</h3><p>{e(t["explore"][p])}</p><span class="go">{t["arrow"]}</span></a>'''
                    for i, (p, c) in enumerate(zip(PAGES[1:], ["teal", "green", "gold", "teal"])))
    form_note = "" if SITE.get("join_form") else f'<p class="caption form-note">{tbc(t)} {e(t["form_soon"])}</p>'
    places = "".join(f'<li><strong>{e(n)}</strong><span>{e(d)}</span></li>' for n, d in t["stations"])
    img = up(lang) + "assets/img/hero/"
    def plane(name, alt=""):
        return (f'<picture><source media="(max-width: 700px)" srcset="{img}{name}-v1-sm.webp">'
                f'<img src="{img}{name}-v1.webp" width="2400" height="1350" alt="{e(alt)}" decoding="async"></picture>')
    # Scrollcraft pinned act. The engine publishes --sc-p (0..1) on the section;
    # site.css turns it into the dune push, the rising dusk and the caravan exit.
    return f'''<section class="hero-sc" data-sc-act="pin" data-sc-span="2.4" aria-label="{e(t["titles"]["index"])}">
<div data-sc-stage class="hero-stage">
<div class="plane plane-dunes" aria-hidden="true">{plane("dunes")}</div>
<div class="plane plane-adrar">{plane("adrar", t["adrar_alt"])}</div>
<div class="plane plane-haze" aria-hidden="true"></div>
<div class="plane plane-caravan" aria-hidden="true">{plane("caravan")}</div>
<div class="wrap hero-copy" data-sc-cue="0 0.30 0" data-sc-rise="0">
<p class="eyebrow first"><span class="marker gold"></span>{e(t["first"])}</p>
<h1 class="display">{t["hero_title"]}</h1>
<p class="lead">{e(t["mission"])}</p>
<div class="btns">{join_btn(lang, t)}<a class="btn btn-secondary" href="{href("partners", lang, lang, "#contact")}">{e(t["cta_partner"])}</a></div>
{form_note}
</div>
<div class="wrap hero-copy2" data-sc-cue="0.68">
<p class="beat">{e(t["beat2"])}</p>
<p class="beat-sub">{e(t["beat2_sub"])}</p>
<ul class="places">{places}</ul>
</div>
</div>
</section>

<section class="stats-band"><div class="wrap">
<ul class="stats-bar">
<li><strong>{e(ltr(SITE["members"], lang))}</strong><span>{e(t["stat_members"])}</span></li>
<li><strong>FST</strong><span>{e(t["stat_fst"])}</span></li>
<li><strong class="code" dir="ltr">{e(SITE["chapter_code"])}</strong><span>{e(t["stat_code"])}</span></li>
</ul>
</div></section>

<section class="band-chalk"><div class="wrap grid cols-2">
<div class="reveal">
<p class="eyebrow"><span class="marker"></span>{e(t["mission_eyebrow"])}</p>
<h2>{t["mission_title"]}</h2>
<p class="lead" style="font-size:19px">{e(t["mission"])}</p>
<p>{e(t["mission_p"])}</p>
</div>
<div class="reveal mission-logos">{logo_pair(lang, t, 180)}<p class="caption">{e(t["logos_caption"])}</p></div>
</div></section>

<section><div class="wrap">
<div class="section-head"><p class="eyebrow"><span class="marker green"></span>{e(t["explore_eyebrow"])}</p><h2>{e(t["explore_title"])}</h2></div>
<div class="grid cols-4">{cards}</div>
</div></section>
{closing(lang, t)}'''


def member_card(m, lang, t, big=False):
    li = (f'<a class="li" href="{e(m["linkedin"])}" rel="noopener">{e(t["linkedin"])}</a>' if m.get("linkedin")
          else f'<span class="li off">{e(t["linkedin_soon"])}</span>')
    focus = f'<p class="focus">{e(pick(m["focus"], lang))}</p>' if m.get("focus") else ""
    return f'''<div class="card member reveal"><div class="avatar">{initials(m["name"])}</div>
<p class="role">{e(pick(m["role"], lang))}</p><h3 dir="ltr">{e(m["name"])}</h3>{focus}{li}</div>'''


def p_about(lang, t):
    adv = TEAM["advisor"]
    board = "".join(member_card(m, lang, t) for m in TEAM["board"])
    return f'''{page_hero(t, t["nav"]["about"], e(t["titles"]["about"]), t["about_lead"])}
<section><div class="wrap grid cols-2" style="align-items:start">
<div class="reveal"><p class="eyebrow"><span class="marker"></span>{e(t["eage_eyebrow"])}</p><h2>{t["eage_title"]}</h2>
<p class="lead" style="font-size:19px">{e(t["eage_p1"])}</p><p>{e(t["eage_p2"])}</p>
<p><a href="https://eage.org" rel="noopener">{e(t["eage_link"])} {t["arrow"]}</a></p></div>
<div class="reveal">{logo_pair(lang, t, 160)}<p class="caption">{e(t["logos_caption"])}</p>
<div class="card advisor"><p class="eyebrow" style="margin:0 0 8px"><span class="marker gold"></span>{e(t["advisor_eyebrow"])}</p>
<h3 dir="ltr">{e(adv["name"])}</h3><p>{e(t["advisor_text"])}</p></div></div>
</div></section>
<section class="band-chalk"><div class="wrap">
<div class="section-head"><p class="eyebrow"><span class="marker green"></span>{e(t["board_eyebrow"])}</p><h2>{t["board_title"]}</h2></div>
<div class="grid board">{board}</div>
</div></section>
{closing(lang, t)}'''


def p_activities(lang, t):
    rows = ""
    for i, a in enumerate(ACTS):
        items = ""
        if a["items"]:
            items = f'<p class="eyebrow" style="margin:16px 0 8px">{e(t["modules"])}</p><ol class="modules">' + "".join(f'<li>{e(pick(x, lang))}</li>' for x in a["items"]) + "</ol>"
        flag = "" if a.get("verified") else " " + tbc(t)
        rows += f'''<article class="road reveal">
<div class="ph">{card_scene(a["scene"])}</div>
<div class="body">
<p class="eyebrow" style="margin:0"><span class="marker {a["color"]}"></span>0{i + 1} · {e(pick(a["kind"], lang))}</p>
<h2>{e(pick(a["title"], lang))}</h2>
<p class="when"><span class="bar">{e(pick(a["when"], lang))}</span>{flag}</p>
<p>{e(pick(a["text"], lang))}</p>{items}
</div></article>'''
    return f'''{page_hero(t, t["acts_eyebrow"], e(t["titles"]["activities"]), t["acts_lead"])}
<section><div class="wrap"><div class="roadmap">{rows}</div>
<div class="notice"><p class="eyebrow">{e(t["propose_label"])}</p><span>{e(t["propose_text"])} {email_html()}</span></div>
</div></section>
{closing(lang, t)}'''


def p_resources(lang, t):
    bens = ""
    for b in SITE["benefits"]:
        flag = "" if b.get("verified") else " " + tbc(t)
        bens += f'''<a class="card benefit reveal" href="{e(b["url"])}" rel="noopener" target="_blank">
<h3 dir="ltr">{e(b["name"])}</h3><p>{e(pick(b["text"], lang))}</p><span class="go">{e(t["open"])} {t["arrow"]}{flag}</span></a>'''
    res = ""
    for r in SITE["research"]:
        tags = "".join(f'<span class="tag">{e(x)}</span>' for x in r["tags"])
        res += f'''<article class="card event reveal"><div class="ph">{card_scene(r["scene"])}</div>
<div class="body"><h3>{e(pick(r["title"], lang))}</h3><p style="margin-top:8px">{e(pick(r["text"], lang))}</p><p class="tags" dir="ltr">{tags}</p></div></article>'''
    return f'''{page_hero(t, t["nav"]["resources"], e(t["titles"]["resources"]), t["res_lead"])}
<section><div class="wrap">
<div class="section-head"><p class="eyebrow"><span class="marker green"></span>{e(t["benefits_eyebrow"])}</p><h2>{t["benefits_title"]}</h2></div>
<div class="grid cols-3">{bens}</div>
<p class="caption" style="margin-top:20px">{e(t["membership_note"])} <a href="https://eage.org/students/awards-support/" rel="noopener">{e(t["membership_link"])} {t["arrow"]}</a></p>
</div></section>
<section class="band-chalk"><div class="wrap">
<div class="section-head"><p class="eyebrow"><span class="marker gold"></span>{e(t["research_eyebrow"])}</p><h2>{t["research_title"]}</h2></div>
<div class="grid cols-2" style="align-items:stretch">{res}</div>
</div></section>
{closing(lang, t)}'''


def p_partners(lang, t):
    u = up(lang)
    why = "".join(f'<div class="card reveal"><p class="eyebrow" style="margin:0"><span class="marker {c}"></span>0{i + 1}</p><h3>{e(h)}</h3><p>{e(p)}</p></div>'
                  for i, ((h, p), c) in enumerate(zip(t["why"], ["teal", "green", "gold", "teal"])))
    orgs = ""
    for o in SITE["outreach"]:
        inner = f'<strong>{e(pick(o["name"], lang))}</strong><span>{e(pick(o["note"], lang))}</span>'
        orgs += (f'<a class="org" href="{e(o["url"])}" rel="noopener" target="_blank">{inner}</a>' if o.get("url")
                 else f'<div class="org">{inner}</div>')
    form = SITE.get("join_form")
    join = (f'<a class="btn btn-primary" href="{e(form)}" rel="noopener" target="_blank">{e(t["cta_join"])}</a>' if form
            else f'<span class="btn btn-primary is-off" aria-disabled="true">{e(t["cta_join"])}</span><p class="caption">{tbc(t)} {e(t["form_soon"])}</p>')
    return f'''{page_hero(t, t["nav"]["partners"], e(t["titles"]["partners"]), t["partners_lead"])}
<section><div class="wrap">
<div class="section-head"><p class="eyebrow"><span class="marker green"></span>{e(t["why_eyebrow"])}</p><h2>{t["why_title"]}</h2></div>
<div class="grid cols-4">{why}</div>
</div></section>
<section class="band-chalk"><div class="wrap">
<div class="section-head"><p class="eyebrow"><span class="marker"></span>{e(t["outreach_eyebrow"])}</p><h2>{e(t["outreach_title"])}</h2></div>
<div class="orgs">{orgs}</div>
<p class="caption" style="margin-top:16px">{e(t["outreach_note"])}</p>
<div class="brochure reveal"><div><h3>{e(t["brochure_title"])}</h3><p>{e(t["brochure_text"])}</p></div>
<a class="btn btn-primary" href="{u}{e(SITE["brochure"])}" download>{e(t["brochure_btn"])}</a></div>
</div></section>
<section id="contact"><div class="wrap grid cols-2" style="align-items:start">
<div class="card"><p class="eyebrow"><span class="marker"></span>{e(t["contact_eyebrow"])}</p><h2 style="font-size:32px">{e(t["contact_title"])}</h2>
<dl class="contact"><dt>{e(t["contact_email"])}</dt><dd>{email_html()}</dd>
<dt>{e(t["contact_linkedin"])}</dt><dd>{linkedin_page(t)}</dd>
<dt>{e(t["contact_place"])}</dt><dd>{e(t["contact_place_v"])}</dd></dl></div>
<div class="card" id="join"><p class="eyebrow"><span class="marker green"></span>{e(t["nav"]["index"] if False else t["cta_join"])}</p><h2 style="font-size:32px">{e(t["join_title"])}</h2>
<p>{e(t["join_text"])}</p><div class="btns">{join}</div></div>
</div></section>'''


RENDER = {"index": p_index, "about": p_about, "activities": p_activities, "resources": p_resources, "partners": p_partners}


def main():
    n = 0
    for lang in LANGS:
        t = T[lang]
        outdir = ROOT if lang == "en" else os.path.join(ROOT, lang)
        os.makedirs(outdir, exist_ok=True)
        for page in PAGES:
            doc = head(lang, page, t) + header(lang, page, t) + RENDER[page](lang, t) + footer(lang, t, page)
            body_class = ' class="home"' if page == "index" else ""
            doc = doc.replace("<body>", f"<body{body_class}>", 1)
            with open(os.path.join(outdir, page + ".html"), "w", encoding="utf-8") as f:
                f.write(doc)
            n += 1
    print(f"built {n} pages")


if __name__ == "__main__":
    main()
