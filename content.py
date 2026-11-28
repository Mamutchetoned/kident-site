# Shared content for all three Ki-Dent website mockups.
# Prices live in prices.json (EUR); everything else is here.

CLINIC = {
    "name_bg": "Ки-Дент",
    "name_en": "Ki-Dent",
    "doctor_bg": "д-р Ирена Христова",
    "doctor_en": "Dr Irena Hristova",
    "phone": "088 640 9513",
    "phone_intl": "+359886409513",
    "address_bg": "бул. „Шипченски проход“ 18, вх. В, ет. 2, ап. С1, 1574 София",
    "address_en": "18 Shipchenski Prohod Blvd, entr. V, fl. 2, apt. S1, 1574 Sofia",
    "building_bg": "сграда Galaxy Trade Center",
    "building_en": "Galaxy Trade Center building",
    "maps_url": "https://www.google.com/maps?cid=8470928042126341515",
    "maps_search": "https://www.google.com/maps/search/?api=1&query=%D0%9A%D0%B8-%D0%94%D0%B5%D0%BD%D1%82+%D0%B4-%D1%80+%D0%98%D1%80%D0%B5%D0%BD%D0%B0+%D0%A5%D1%80%D0%B8%D1%81%D1%82%D0%BE%D0%B2%D0%B0",
    "rating": "5,0",
    "reviews": 13,
}

# Monday-first; None = closed
HOURS = [
    ("Понеделник", "Monday", "13:00 – 19:00"),
    ("Вторник", "Tuesday", "13:00 – 19:00"),
    ("Сряда", "Wednesday", "09:00 – 17:00"),
    ("Четвъртък", "Thursday", "13:00 – 19:00"),
    ("Петък", "Friday", "09:00 – 17:00"),
    ("Събота", "Saturday", None),
    ("Неделя", "Sunday", None),
]

CATEGORIES = [
    ("kids", "За деца", "For children"),
    ("prevent", "Профилактика", "Prevention"),
    ("treat", "Лечение", "Treatment"),
    ("surgery", "Хирургия и импланти", "Surgery & implants"),
    ("prosth", "Коронки и протези", "Crowns & dentures"),
    ("aesth", "Избелване", "Whitening"),
]

# key, category, icon, nzok, bg name, en name, bg desc, en desc, bg time, en time
PROCEDURES = [
    ("exam", "prevent", "exam", True,
     "Преглед и консултация", "Check-up and consultation",
     "Оглеждаме всеки зъб и венците, говорим за оплакванията ви и правим план с цени, преди да започнем каквото и да е.",
     "We check every tooth and the gums, talk through your concerns and give you a plan with prices before anything starts.",
     "20–30 мин", "20–30 min"),
    ("xray", "prevent", "xray", False,
     "Секторна рентгенография", "Dental X-ray (single)",
     "Малка снимка на един-два зъба. Показва кариес между зъбите и състоянието на корените, които не се виждат с око.",
     "A small image of one or two teeth. It shows decay between teeth and the roots, which can't be seen by eye.",
     "5 мин", "5 min"),
    ("cleaning", "prevent", "cleaning", False,
     "Професионално почистване", "Professional cleaning",
     "Премахваме зъбния камък с ултразвук, полираме и почистваме оцветяванията с AirFlow. Препоръчваме го веднъж или два пъти годишно.",
     "We remove tartar with ultrasound, polish and clear stains with AirFlow. We recommend it once or twice a year.",
     "45–60 мин", "45–60 min"),
    ("kids_exam", "kids", "kids_exam", True,
     "Детски преглед", "Children's check-up",
     "Спокойно запознанство с кабинета и стола. Детето разглежда инструментите, а ние преглеждаме зъбките и даваме съвети на родителите.",
     "A calm first meeting with the room and the chair. Your child looks at the tools while we check the teeth and give parents advice.",
     "20–30 мин", "20–30 min"),
    ("kids_filling", "kids", "kids_filling", True,
     "Пломба на млечен зъб", "Filling on a baby tooth",
     "Почистваме кариеса и запълваме с цветен или естествено изглеждащ материал. Млечните зъби пазят място за постоянните.",
     "We remove the decay and fill the tooth with a coloured or natural-looking material. Baby teeth hold the space for adult teeth.",
     "20–30 мин", "20–30 min"),
    ("sealant", "kids", "sealant", False,
     "Силанти (запечатване)", "Fissure sealant",
     "Тънко защитно покритие върху дъвкателните бразди на новите кътници. Без пробиване и без упойка.",
     "A thin protective coating on the chewing grooves of new molars. No drilling and no injection.",
     "10 мин / зъб", "10 min / tooth"),
    ("fluoride", "kids", "fluoride", False,
     "Флуорна апликация", "Fluoride varnish",
     "Нанасяме флуорен лак, който укрепва емайла и намалява риска от кариес. Безболезнено и бързо.",
     "We paint on a fluoride varnish that strengthens enamel and lowers the risk of decay. Quick and painless.",
     "10 мин", "10 min"),
    ("milk_extraction", "kids", "milk_extraction", True,
     "Вадене на млечен зъб", "Baby tooth removal",
     "Когато млечното зъбче не пада само или е силно увредено. С повърхностна и локална упойка и много търпение.",
     "When a baby tooth won't come out on its own or is badly damaged. With numbing gel, local anaesthetic and plenty of patience.",
     "15 мин", "15 min"),
    ("filling", "treat", "filling", True,
     "Фотополимерна пломба", "Tooth-coloured filling",
     "Почистваме кариеса и възстановяваме зъба с материал в цвета на зъба, който се втвърдява със синя светлина.",
     "We remove the decay and rebuild the tooth with a tooth-coloured material that is hardened with a blue light.",
     "30–60 мин", "30–60 min"),
    ("rct1", "treat", "rct1", False,
     "Коренно лечение – еднокоренов зъб", "Root canal – single root",
     "Когато нервът е възпален или умрял: почистваме канала на корена, дезинфекцираме го и го запечатваме, за да запазим зъба.",
     "When the nerve is inflamed or dead, we clean the root canal, disinfect it and seal it so the tooth can be kept.",
     "1–2 посещения", "1–2 visits"),
    ("rct2", "treat", "rct2", False,
     "Коренно лечение – многокоренов зъб", "Root canal – multi-root",
     "Същото лечение при кътниците, които имат два до четири канала. Отнема повече време и прецизност.",
     "The same treatment for molars, which have two to four canals. It takes more time and precision.",
     "2–3 посещения", "2–3 visits"),
    ("perio", "treat", "perio", False,
     "Пародонтално лечение (кюретаж)", "Gum treatment (deep cleaning)",
     "Дълбоко почистване под венеца при кървящи венци и джобове. Спира възпалението и пази зъбите от разклащане.",
     "Deep cleaning below the gum line for bleeding gums and pockets. It stops inflammation and keeps teeth from loosening.",
     "45 мин / квадрант", "45 min / quadrant"),
    ("extraction", "surgery", "extraction", True,
     "Екстракция (вадене на зъб)", "Tooth extraction",
     "Когато зъбът не може да бъде спасен. Под локална упойка, с указания как да се грижите след това.",
     "When a tooth can't be saved. Under local anaesthetic, with clear aftercare instructions.",
     "20–30 мин", "20–30 min"),
    ("wisdom", "surgery", "wisdom", False,
     "Вадене на мъдрец", "Wisdom tooth removal",
     "Мъдреците често растат накриво или не изникват напълно. Оценяваме по снимка и вадим внимателно, понякога с малък разрез.",
     "Wisdom teeth often grow at an angle or only partly come through. We assess them on an X-ray and remove them carefully, sometimes with a small incision.",
     "30–60 мин", "30–60 min"),
    ("implant", "surgery", "implant", False,
     "Имплант", "Dental implant",
     "Титанов винт, който заменя корена на липсващ зъб. След зарастване върху него се поставя коронка.",
     "A titanium screw that replaces the root of a missing tooth. Once it has healed, a crown is fitted on top.",
     "3–6 месеца общо", "3–6 months in total"),
    ("crown_pfm", "prosth", "crown_pfm", False,
     "Метало-керамична коронка", "Porcelain-fused-to-metal crown",
     "Здрава „шапка“ върху силно разрушен зъб: метална основа, покрита с керамика в цвета на зъбите.",
     "A strong cap over a badly damaged tooth: a metal base covered with tooth-coloured porcelain.",
     "2–3 посещения", "2–3 visits"),
    ("crown_zr", "prosth", "crown_zr", False,
     "Циркониева коронка", "Zirconia crown",
     "Коронка без метал, много здрава и естествено изглеждаща. Подходяща и за предни, и за дъвкателни зъби.",
     "A metal-free crown that is very strong and looks natural. Suitable for both front and back teeth.",
     "2–3 посещения", "2–3 visits"),
    ("denture", "prosth", "denture", True,
     "Цяла протеза", "Full denture",
     "Подвижна протеза при липса на всички зъби в челюстта. Взимаме отпечатъци и пробваме, докато стои удобно.",
     "A removable denture when all teeth in a jaw are missing. We take impressions and do fittings until it sits comfortably.",
     "4–5 посещения", "4–5 visits"),
    ("whitening", "aesth", "whitening", False,
     "Избелване в кабинета", "In-office whitening",
     "Избелващ гел и светлина в рамките на едно посещение. Преди това почистваме зъбите и проверяваме за чувствителност.",
     "Whitening gel and light in a single visit. We clean the teeth first and check for sensitivity.",
     "60–90 мин", "60–90 min"),
    ("whitening_home", "aesth", "whitening_home", False,
     "Домашно избелване с шини", "Home whitening with trays",
     "Правим шини точно по вашите зъби и ви даваме гел за няколко седмици у дома. По-бавно, но щадящо.",
     "We make trays shaped to your teeth and give you gel for a few weeks at home. Slower, but gentle.",
     "2–3 седмици", "2–3 weeks"),
]

# Inline SVG illustrations, 64x64, stroke = currentColor, accent = var(--ill)
_TOOTH = ("M21 9c-7 0-11 5-11 12 0 8 4 11 5 18 1 8 2 16 6 16s4-10 6-16c1-3 3-4 5-4s4 1 5 4"
          "c2 6 2 16 6 16s5-8 6-16c1-7 5-10 5-18 0-7-4-12-11-12-5 0-7 3-11 3s-6-3-11-3z")
_SMALL = ("M24 14c-5 0-8 4-8 9 0 6 3 8 4 13 1 6 2 12 5 12s3-7 4-11c1-2 2-3 3-3s2 1 3 3"
          "c1 4 1 11 4 11s4-6 5-12c1-5 4-7 4-13 0-5-3-9-8-9-4 0-5 2-8 2s-4-2-8-2z")
_INCISOR = "M24 8c-6 0-9 4-9 10 0 7 3 12 5 18 2 8 4 20 12 20s10-12 12-20c2-6 5-11 5-18 0-6-3-10-9-10-3 0-5 1-8 1s-5-1-8-1z"


def _svg(body):
    return ('<svg viewBox="0 0 64 64" aria-hidden="true" fill="none" stroke="currentColor" '
            'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">' + body + '</svg>')


def _star(x, y):
    return (f'<path d="M{x} {y-5}l1.5 3.3 3.5.4-2.6 2.4.7 3.5-3.1-1.8-3.1 1.8.7-3.5-2.6-2.4 3.5-.4z" '
            f'fill="var(--ill)" stroke="none"/>')


ICONS = {
    "exam": _svg(f'<path d="{_TOOTH}" transform="translate(-4 -2) scale(.9)"/>'
                 '<circle cx="47" cy="44" r="7" fill="var(--ill)" fill-opacity=".35"/><path d="M52 49l8 8"/>'),
    "xray": _svg('<rect x="8" y="8" width="48" height="48" rx="6" fill="var(--ill)" fill-opacity=".18"/>'
                 f'<path d="{_SMALL}" transform="translate(8 6) scale(.75)"/><path d="M14 16h6M14 50h8"/>'),
    "cleaning": _svg(f'<path d="{_TOOTH}" transform="translate(2 4) scale(.85)"/>'
                     '<path d="M50 6v8M46 10h8M12 6v6M9 9h6" stroke="var(--ill)" stroke-width="2.6"/>'
                     '<path d="M22 20c3-3 7-3 9 0" stroke="var(--ill)"/>'),
    "kids_exam": _svg(f'<path d="{_SMALL}" transform="translate(0 6)"/>' + _star(50, 12)
                      + '<circle cx="28" cy="32" r="1.6" fill="currentColor"/><circle cx="36" cy="32" r="1.6" fill="currentColor"/>'
                      '<path d="M28 38c2 2 6 2 8 0"/>'),
    "kids_filling": _svg(f'<path d="{_SMALL}" transform="translate(0 6)"/>'
                         '<path d="M26 26c3-3 9-3 12 0-2 4-10 4-12 0z" fill="var(--ill)" stroke="none"/>' + _star(52, 10)),
    "sealant": _svg(f'<path d="{_TOOTH}" transform="translate(2 8) scale(.85)"/>'
                    '<path d="M12 14c6-6 10 0 14-4s8 2 12-2 8 2 14-2" stroke="var(--ill)" stroke-width="3.4"/>'),
    "fluoride": _svg(f'<path d="{_SMALL}" transform="translate(-4 6)"/>'
                     '<path d="M50 6c-4 6-7 9-7 13a7 7 0 0 0 14 0c0-4-3-7-7-13z" fill="var(--ill)" fill-opacity=".55"/>'),
    "milk_extraction": _svg(f'<path d="{_SMALL}" transform="translate(0 -2) scale(.9)"/>'
                            '<path d="M8 50c8 4 40 4 48 0" stroke="var(--ill)"/><path d="M52 30V10m-5 5 5-5 5 5"/>'),
    "filling": _svg(f'<path d="{_TOOTH}"/>'
                    '<path d="M22 18c4-4 16-4 20 0-2 7-18 7-20 0z" fill="var(--ill)" stroke="none"/>'),
    "rct1": _svg(f'<path d="{_INCISOR}"/><path d="M32 16v34" stroke="var(--ill)" stroke-width="3.6"/>'),
    "rct2": _svg(f'<path d="{_TOOTH}"/>'
                 '<path d="M26 18c-2 10-4 22-5 32M38 18c2 10 4 22 5 32" stroke="var(--ill)" stroke-width="3.4"/>'),
    "perio": _svg(f'<path d="{_TOOTH}" transform="translate(-2 0) scale(.9)"/>'
                  '<path d="M4 32c8-5 14 3 20-2s10 4 16-1 12 4 20-1" stroke="var(--ill)" stroke-width="3"/>'
                  '<path d="M56 6l-8 24"/>'),
    "extraction": _svg(f'<path d="{_TOOTH}" transform="translate(-2 -4) scale(.85)"/>'
                       '<path d="M4 56c10-5 46-5 56 0" stroke="var(--ill)"/><path d="M56 34V12m-5 5 5-5 5 5"/>'),
    "wisdom": _svg(f'<path d="{_TOOTH}" transform="rotate(-22 32 32) translate(0 4) scale(.85)"/>'
                   '<path d="M4 54c10-4 46-4 56 0" stroke="var(--ill)"/>'),
    "implant": _svg('<path d="M20 8c-5 0-8 4-8 9 0 6 6 8 20 8s20-2 20-8c0-5-3-9-8-9-4 0-6 2-12 2s-8-2-12-2z"/>'
                    '<path d="M4 30h56" stroke="var(--ill)"/>'
                    '<path d="M26 30h12l-2 26h-8z" fill="var(--ill)" fill-opacity=".35"/>'
                    '<path d="M24 36h16M25 42h14M26 48h12"/>'),
    "crown_pfm": _svg('<path d="M24 30h16v8c0 8-2 18-8 18s-8-10-8-18z"/>'
                      '<path d="M14 30c0-14 6-22 18-22s18 8 18 22z" fill="var(--ill)" fill-opacity=".3"/>'
                      '<path d="M18 30c0-10 5-17 14-17s14 7 14 17" stroke-dasharray="3 3"/>'),
    "crown_zr": _svg('<path d="M24 30h16v8c0 8-2 18-8 18s-8-10-8-18z"/>'
                     '<path d="M14 30c0-14 6-22 18-22s18 8 18 22z" fill="var(--ill)" fill-opacity=".55"/>'
                     '<path d="M22 16c2-2 5-3 8-3" stroke-width="3"/>'),
    "denture": _svg('<path d="M8 40c0-18 10-30 24-30s24 12 24 30" fill="var(--ill)" fill-opacity=".3"/>'
                    '<path d="M14 38c0-4 3-6 5-6s4 2 4 6M23 30c0-4 3-6 5-6s4 2 4 6M32 30c0-4 3-6 5-6s4 2 4 6M41 38c0-4 3-6 5-6s4 2 4 6"/>'
                    '<path d="M8 40c6 8 42 8 48 0"/>'),
    "whitening": _svg(f'<path d="{_TOOTH}" transform="translate(6 12) scale(.8)"/>'
                      '<path d="M8 8l6 6M32 2v8M56 8l-6 6" stroke="var(--ill)" stroke-width="3"/>'),
    "whitening_home": _svg('<path d="M10 22c0 18 10 32 22 32s22-14 22-32" fill="var(--ill)" fill-opacity=".25"/>'
                           '<path d="M18 22c0 12 6 22 14 22s14-10 14-22"/><path d="M10 22h8M46 22h8"/>'
                           '<path d="M50 4v8M46 8h8" stroke="var(--ill)"/>'),
    "child": _svg(f'<path d="{_SMALL}" transform="translate(0 4)"/>'
                  '<circle cx="28" cy="30" r="1.8" fill="currentColor"/><circle cx="36" cy="30" r="1.8" fill="currentColor"/>'
                  '<path d="M27 36c3 3 7 3 10 0"/>' + _star(12, 12) + _star(54, 18)),
}

# UI strings: key -> (bg, en)
T = {
    "nav_about": ("За нас", "About"),
    "nav_kids": ("Деца", "Children"),
    "nav_prices": ("Цени", "Prices"),
    "nav_reviews": ("Отзиви", "Reviews"),
    "nav_contact": ("Контакти", "Contact"),
    "book": ("Запишете час", "Book a visit"),
    "call": ("Обадете се", "Call us"),
    "nzok": ("Работим с НЗОК", "NHIF contract (НЗОК)"),
    "nzok_short": ("НЗОК", "NHIF"),
    "kids_welcome": ("Приемаме и деца", "Children welcome"),
    "rating_label": ("в Google", "on Google"),
    "reviews_word": ("отзива", "reviews"),
    "about_title": ("Лекарят", "Your dentist"),
    "about_p1": ("Д-р Ирена Христова работи с търпение и внимание към детайла. Всяко лечение започва с разговор: какво ви притеснява, какви са възможностите и колко ще струват.",
                 "Dr Irena Hristova works with patience and attention to detail. Every treatment starts with a conversation about what bothers you, what the options are and what they cost."),
    "about_p2": ("Кабинетът е малък и спокоен. Тук няма бързане и няма поточна линия: на един час има един пациент.",
                 "The practice is small and calm. Nobody is rushed and there is no conveyor belt: one appointment slot, one patient."),
    "photo_doctor": ("Снимка на д-р Христова", "Photo of Dr Hristova"),
    "photo_room": ("Снимка на кабинета", "Photo of the treatment room"),
    "photo_wall": ("Стената с детски рисунки", "The wall of children's drawings"),
    "photo_hint": ("място за снимка", "photo placeholder"),
    "kids_title": ("Деца", "Children"),
    "kids_lead": ("Много от най-малките ни пациенти идват без страх и си тръгват с рисунка на стената.",
                  "Many of our youngest patients arrive without fear and leave a drawing on our wall."),
    "kids_p": ("Първото посещение е запознанство: детето сяда на стола, разглежда огледалцето и лампата и решава кога е готово. Обясняваме всичко с думи, които разбира.",
               "The first visit is just a meeting. Your child sits in the chair, looks at the mirror and the lamp, and decides when they're ready. We explain everything in words they understand."),
    "kids_b1": ("Първи преглед от около 2–3-годишна възраст", "First check-up from about age 2–3"),
    "kids_b2": ("Силанти и флуор за защита на новите зъби", "Sealants and fluoride to protect new teeth"),
    "kids_b3": ("Профилактичните прегледи се поемат от НЗОК", "Check-ups covered by the NHIF (НЗОК)"),
    "kids_b4": ("Родителят остава с детето през цялото време", "A parent stays with the child the whole time"),
    "prices_title": ("Услуги и цени", "Treatments and prices"),
    "prices_lead": ("Цените са ориентировъчни. Точната сума ви казваме след преглед, преди да започнем.",
                    "Prices are a guide. We tell you the exact amount after the check-up, before we start."),
    "from": ("от", "from"),
    "all": ("Всички", "All"),
    "nzok_note": ("НЗОК: част от тези дейности се поемат по договор с НЗОК в рамките на годишния пакет на пациента. Попитайте ни при записване.",
                  "NHIF (НЗОК): some of these are covered under our NHIF contract, within each patient's yearly allowance. Ask us when you book."),
    "steps_title": ("Как протича първото посещение", "Your first visit"),
    "s1": ("Обаждате се", "You call"), "s1d": ("Избираме удобен час, без чакане на опашка.", "We pick a time that suits you, no queueing."),
    "s2": ("Преглед и разговор", "Check-up and talk"), "s2d": ("Оглеждаме, при нужда правим снимка и обясняваме какво виждаме.", "We examine, take an X-ray if needed and explain what we see."),
    "s3": ("План и цена", "Plan and price"), "s3d": ("Получавате ясен план с цена. Вие решавате кога и дали да започнем.", "You get a clear plan with a price. You decide if and when we start."),
    "s4": ("Лечение", "Treatment"), "s4d": ("Работим спокойно и с упойка, когато е нужна.", "We work calmly, with anaesthetic whenever it's needed."),
    "reviews_title": ("Какво казват пациентите", "What patients say"),
    "reviews_note": ("Откъси от отзиви в Google (за макета)", "Excerpts from Google reviews (mock-up)"),
    "fb_title": ("Оставете отзив", "Leave feedback"),
    "fb_lead": ("Кажете ни как мина посещението ви. Отзивите се публикуват след преглед от кабинета.",
                "Tell us how your visit went. Reviews are published after the practice has read them."),
    "fb_name": ("Име (по желание)", "Name (optional)"),
    "fb_rating": ("Оценка", "Rating"),
    "fb_text": ("Вашият отзив", "Your feedback"),
    "fb_consent": ("Съгласен/на съм отзивът ми да бъде публикуван на сайта", "I agree that my feedback may be published on this site"),
    "fb_send": ("Изпрати отзива", "Send feedback"),
    "fb_thanks": ("Благодарим! Отзивът е получен и ще бъде прегледан. (В макета нищо не се изпраща.)",
                  "Thank you! Your feedback was received and will be reviewed. (Nothing is sent in this mock-up.)"),
    "fb_google": ("Или оставете отзив в Google", "Or leave a review on Google"),
    "fb_err": ("Напишете няколко думи и изберете оценка.", "Write a few words and choose a rating."),
    "contact_title": ("Контакти и работно време", "Contact and opening hours"),
    "address": ("Адрес", "Address"),
    "phone": ("Телефон", "Phone"),
    "hours": ("Работно време", "Opening hours"),
    "closed": ("почивен ден", "closed"),
    "directions": ("Упътване в Google Maps", "Directions in Google Maps"),
    "copy": ("Копирай", "Copy"),
    "copied": ("Копирано", "Copied"),
    "by_appt": ("Приемаме със записан час", "By appointment"),
    "footer": ("Индивидуална практика за първична дентална помощ", "Individual primary dental care practice"),
    "mock": ("Макет", "Mock-up"),
    "hero_kicker": ("Дентален кабинет в София", "Dental practice in Sofia"),
}

REVIEWS = [
    ("Сами Н.", "Samy N.",
     "Най-добрият зъболекар в София. Вижте само детските рисунки, с които ѝ благодарят. Търпелива, професионална, внимателна към детайла.",
     "Best dentist in Sofia. Just look at the children's drawings thanking her. Patient, professional, attentive to detail."),
    ("Владислав А.", "Vladislav A.",
     "Отличен специалист и прекрасен човек. Намира общ език с децата. Горещо препоръчвам!",
     "An excellent specialist and a wonderful person. She gets on with children. Highly recommended!"),
    ("Диляна Р.", "Dilyana R.",
     "Изключително внимателна и мила, работи с грижа към пациента. Дойдох по препоръка преди две години и оттогава не съм я сменяла.",
     "Extremely attentive and kind, works with real care. I came on a friend's recommendation two years ago and have stayed ever since."),
]
