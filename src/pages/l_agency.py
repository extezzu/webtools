# Сайт агентства продвижения «Reachwell» (специализация: только продвижение, решение владельца 2026-12-03).
# Страницы: хаб на EN/UA/RU и отдельные страницы SEO, платной рекламы и SMM на трёх языках.
# Только честные образцы: клиентских проектов, кейсов и отзывов нет, это сказано на странице.
# Цены: autonomous-income/agency/PRICE.md и hq/products/agency/SERVICE_MATRIX.md. Реквизиты оплаты не публикуются.
NAME = "Reachwell"
MAIL = "reachwell.agency@proton.me"
BASEP = "studio/"
LANGS = ["en", "ua", "ru"]
HL = {"en": "en", "ua": "uk", "ru": "ru"}
PREFIX = {"en": "studio/", "ua": "studio/ua/", "ru": "studio/ru/"}
SITE = "https://extezzu.github.io/webtools/"

# ---- интерфейс ----
UI = {
 "en": dict(h1=f"{NAME}: promotion agency for small and mid-size businesses",
  intro="We cover the same set of promotion services a full-service digital agency does: SEO, paid ads setup and management, social media, content, analytics, email, launches and outreach. Work is done by AI agents under the supervision of a founder with 10+ years in digital marketing agencies and a master's degree in Digital Marketing. A person approves everything before it reaches you, and we say so in our first message. English, Ukrainian and Russian.",
  status="Status: new agency, no paid orders yet. No client cases or reviews exist, so we show none. The samples at the bottom are demo concepts for invented brands.",
  svc="Services and prices", svc_note="From-prices in USD (Ukraine: UAH). The final price is fixed in a quote after we read your brief. Ad budgets, printing and paid tools are paid by you directly to the platform. Work starts after payment.",
  col=("Service", "What you get", "From, USD", "From, UAH"), more="Details", month="/ month", art="per article",
  how="How it works", steps=["You send a short brief with the form below.","Within one working day we reply with questions or a scope, timeline and fixed price.","Work starts after payment: small orders 100% upfront, retainers monthly in advance, larger projects 50/50.","You get a draft, two rounds of changes are included, then final files and a report with real metrics from the tools."],
  rules="Honest rules", rl=["<b>AI disclosure.</b> AI-generated material is labelled where the law requires it, and ads are marked as ads.","<b>No fake growth.</b> No bought followers, bots, spam, bought links or breaking platform rules.","<b>No promises about results.</b> We do not guarantee rankings, subscribers or sales. Reports show metrics from your analytics and search console.","<b>Your access stays yours.</b> We work through invitations with minimal rights and you can revoke them at any time. We never ask for passwords or payment cards.","<b>Your content stays yours.</b> Used only for your project.","<b>No tracking on this site.</b> No cookies, no third-party scripts."],
  pay="Payment: international clients pay by card link, PayPal or Stripe (details with the quote); Ukraine: transfer to a card, details with the quote. We never ask for payment before an agreed quote.",
  form="Send a brief", f_name="Your name", f_contact="Email or Telegram", f_svc="Service", f_site="Your site or product (link)", f_goal="Goal, deadline, budget range", f_btn="Prepare the email", f_alt="or open a request on GitHub",
  f_note="This page has no backend. The button builds an email in your mail app; nothing is sent until you press Send there.",
  demo="Demo concepts", demo_note="Invented brands made by us to show process. Not client work.",
  about="Who runs it", about_t="The founder worked in digital marketing agencies from 2006 to 2017 as a senior digital marketer and holds a master's degree in Digital Marketing (KNUTD). AI agents prepare the drafts and checks; the founder reviews strategy and approves deliveries.",
  offline="Ukraine, offline add-on: flyer or business card layout 1500 UAH, coordination of printing or a promo event 2000 UAH. Printing is paid by you.",
  other="Other languages", home="All services", back="Back to all services", incl="What is included", stp="How the work goes", nope="What we do not do", ask="Get a quote"),
 "ua": dict(h1=f"{NAME}: агенція просування для малого й середнього бізнесу",
  intro="Ми закриваємо той самий набір послуг просування, що й повносервісне діджитал-агентство: SEO, налаштування й ведення платної реклами, соцмережі, контент, аналітика, email, запуски та аутріч. Роботу виконують AI-агенти під наглядом засновника з 10+ роками досвіду в агенціях інтернет-маркетингу та магістерським дипломом з цифрового маркетингу. Усе, що доходить до вас, затверджує людина, і ми кажемо про це з першого повідомлення. Працюємо українською, російською та англійською.",
  status="Статус: нова агенція, платних замовлень ще немає. Кейсів і відгуків немає, тому ми їх не показуємо. Приклади внизу це демо-концепції для вигаданих брендів.",
  svc="Послуги та ціни", svc_note="Ціни «від» у гривнях (для міжнародних клієнтів у USD). Остаточну ціну фіксуємо в пропозиції після брифу. Рекламний бюджет, друк і платні сервіси ви оплачуєте напряму майданчику. Роботу починаємо після оплати.",
  col=("Послуга", "Що ви отримуєте", "Від, грн", "Від, USD"), more="Докладніше", month="/ міс", art="за статтю",
  how="Як ми працюємо", steps=["Ви надсилаєте короткий бриф через форму нижче.","Протягом робочого дня відповідаємо питаннями або обсягом, термінами та фіксованою ціною.","Робота стартує після оплати: малі замовлення 100% наперед, ретейнер щомісяця наперед, великі проєкти 50/50.","Ви отримуєте чернетку, дві ітерації правок у ціні, потім фінальні файли й звіт із реальними метриками з інструментів."],
  rules="Чесні правила", rl=["<b>Маркування ШІ.</b> Матеріали, створені ШІ, маркуємо там, де цього вимагає закон, а рекламу позначаємо як рекламу.","<b>Без фальшивого росту.</b> Ніяких накруток, ботів, спаму, купівлі посилань і порушення правил майданчиків.","<b>Без обіцянок результату.</b> Ми не гарантуємо позиції, підписників чи продажі. У звітах метрики з вашої аналітики та Search Console.","<b>Доступи залишаються вашими.</b> Працюємо через запрошення з мінімальними правами, ви можете відкликати їх будь-коли. Паролі та платіжні картки не просимо.","<b>Ваш контент залишається вашим.</b> Використовуємо лише для вашого проєкту.","<b>Без трекінгу на цьому сайті.</b> Без cookies і сторонніх скриптів."],
  pay="Оплата: Україна, переказ на картку (реквізити разом із пропозицією); міжнародні клієнти, посилання на оплату карткою, PayPal або Stripe. До узгодженої пропозиції оплату не просимо.",
  form="Надіслати бриф", f_name="Ваше ім'я", f_contact="Email або Telegram", f_svc="Послуга", f_site="Ваш сайт або продукт (посилання)", f_goal="Мета, терміни, бюджет", f_btn="Підготувати лист", f_alt="або відкрити запит на GitHub",
  f_note="На сторінці немає серверної частини. Кнопка формує лист у вашій поштовій програмі, нічого не відправляється, доки ви самі не натиснете «Надіслати».",
  demo="Демо-концепції", demo_note="Вигадані бренди, зроблені нами, щоб показати процес. Це не клієнтські роботи.",
  about="Хто керує", about_t="Засновник працював в агенціях інтернет-маркетингу з 2006 по 2017 рік на посаді senior digital marketer і має магістерський диплом з цифрового маркетингу (КНУТД). AI-агенти готують чернетки й перевірки, засновник перевіряє стратегію та затверджує здачу.",
  offline="Україна, офлайн-доповнення: макет флаєра чи візитки 1 500 грн, координація друку або акції 2 000 грн. Друк оплачуєте ви.",
  other="Інші мови", home="Усі послуги", back="До всіх послуг", incl="Що входить", stp="Як іде робота", nope="Чого ми не робимо", ask="Отримати пропозицію"),
 "ru": dict(h1=f"{NAME}: агентство продвижения для малого и среднего бизнеса",
  intro="Мы закрываем тот же набор услуг продвижения, что и полносервисное диджитал-агентство: SEO, настройка и ведение платной рекламы, соцсети, контент, аналитика, email, запуски и аутрич. Работу выполняют AI-агенты под надзором основателя с 10+ годами опыта в агентствах интернет-маркетинга и магистерским дипломом по цифровому маркетингу. Всё, что доходит до вас, утверждает человек, и мы говорим об этом с первого сообщения. Работаем на русском, украинском и английском.",
  status="Статус: новое агентство, платных заказов пока нет. Кейсов и отзывов нет, поэтому мы их не показываем. Примеры внизу это демо-концепции для вымышленных брендов.",
  svc="Услуги и цены", svc_note="Цены «от» в гривнах (для международных клиентов в USD). Окончательную цену фиксируем в предложении после брифа. Рекламный бюджет, печать и платные сервисы вы оплачиваете напрямую площадке. Работа начинается после оплаты.",
  col=("Услуга", "Что вы получаете", "От, грн", "От, USD"), more="Подробнее", month="/ мес", art="за статью",
  how="Как мы работаем", steps=["Вы отправляете короткий бриф через форму ниже.","В течение рабочего дня отвечаем вопросами или объёмом, сроками и фиксированной ценой.","Работа стартует после оплаты: малые заказы 100% вперёд, ретейнер помесячно вперёд, крупные проекты 50/50.","Вы получаете черновик, две итерации правок включены, затем финальные файлы и отчёт с реальными метриками из инструментов."],
  rules="Честные правила", rl=["<b>Маркировка ИИ.</b> Материалы, созданные ИИ, маркируем там, где этого требует закон, а рекламу помечаем как рекламу.","<b>Без фальшивого роста.</b> Никаких накруток, ботов, спама, покупки ссылок и нарушения правил площадок.","<b>Без обещаний результата.</b> Мы не гарантируем позиции, подписчиков или продажи. В отчётах метрики из вашей аналитики и Search Console.","<b>Доступы остаются вашими.</b> Работаем через приглашения с минимальными правами, вы можете отозвать их в любой момент. Пароли и платёжные карты не просим.","<b>Ваш контент остаётся вашим.</b> Используем только для вашего проекта.","<b>Без трекинга на этом сайте.</b> Без cookies и сторонних скриптов."],
  pay="Оплата: Украина, перевод на карту (реквизиты вместе с предложением); международные клиенты, ссылка на оплату картой, PayPal или Stripe. До согласованного предложения оплату не просим.",
  form="Отправить бриф", f_name="Ваше имя", f_contact="Email или Telegram", f_svc="Услуга", f_site="Ваш сайт или продукт (ссылка)", f_goal="Цель, сроки, бюджет", f_btn="Подготовить письмо", f_alt="или открыть запрос на GitHub",
  f_note="На странице нет серверной части. Кнопка формирует письмо в вашей почтовой программе, ничего не отправляется, пока вы сами не нажмёте «Отправить».",
  demo="Демо-концепции", demo_note="Вымышленные бренды, сделанные нами, чтобы показать процесс. Это не клиентские работы.",
  about="Кто руководит", about_t="Основатель работал в агентствах интернет-маркетинга с 2006 по 2017 год на позиции senior digital marketer и имеет магистерский диплом по цифровому маркетингу (КНУТД). AI-агенты готовят черновики и проверки, основатель проверяет стратегию и утверждает сдачу.",
  offline="Украина, офлайн-дополнение: макет флаера или визитки 1 500 грн, координация печати или акции 2 000 грн. Печать оплачиваете вы.",
  other="Другие языки", home="Все услуги", back="Ко всем услугам", incl="Что входит", stp="Как идёт работа", nope="Чего мы не делаем", ask="Получить предложение"),
}

# ---- услуги: id, (usd, uah, единица), тексты по языкам: (название, коротко, [состав], [шаги], [не делаем]) ----
# Шаги и «не делаем» есть только у услуг с отдельной страницей (seo, paid, smm).
S = [
 ("audit", (300, 6000, ""), {
  "en": ("Promotion audit + 30-day plan", "Where you stand in search, social and directories, and what to do first.", ["Search presence: indexing, titles, snippets, competitors' visible keywords","Social profiles and directory listings check","Offer and landing page review (clarity, calls to action, trust signals)","Prioritised 30-day plan with owners and expected effort"], [], []),
  "ua": ("Аудит просування + план на 30 днів", "Де ви зараз у пошуку, соцмережах і каталогах і що робити першим.", ["Присутність у пошуку: індексація, заголовки, сніпети, видимі ключові слова конкурентів","Перевірка соцмереж і каталогів","Огляд оферу та посадкової сторінки (чіткість, заклики до дії, сигнали довіри)","Пріоритезований план на 30 днів з обсягом робіт"], [], []),
  "ru": ("Аудит продвижения + план на 30 дней", "Где вы сейчас в поиске, соцсетях и каталогах и что делать первым.", ["Присутствие в поиске: индексация, заголовки, сниппеты, видимые ключевые слова конкурентов","Проверка соцсетей и каталогов","Обзор оффера и посадочной страницы (ясность, призывы к действию, сигналы доверия)","Приоритизированный план на 30 дней с объёмом работ"], [], [])}),
 ("seo", (600, 14000, "m"), {
  "en": ("SEO: audit, optimization, monthly support", "Technical and on-page SEO, semantic core, content map and ethical link building.", ["Technical audit: crawl, indexing, speed, mobile, structured data, redirects, duplicates","Semantic core and keyword clustering mapped to pages","On-page fixes: titles, headings, internal linking, schema markup","Content plan and briefs for new pages and articles","Local SEO: Google Business Profile and local listings","Ethical link building: relevant directories, partner pages, digital PR outreach drafts","Monthly report from Search Console and analytics"],
   ["Audit and goals: we read your site, Search Console and competitors, and agree on target queries and metrics.","Fixes: a ticket list for your developer or direct edits if you give us CMS access; every change is listed in the report.","Content: briefs and drafts for pages that answer real queries, edited and approved by a person.","Monthly cycle: positions, clicks and conversions from your tools, what worked, what we do next month."],
   ["Guaranteed rankings or a promised date for the first place","Bought links, link farms and private blog networks","Mass auto-generated pages and doorway pages","Hiding text or other tricks that break Google's spam policies"]),
  "ua": ("SEO: аудит, оптимізація, щомісячний супровід", "Технічне й on-page SEO, семантичне ядро, контент-мапа та етичне лінкбілдінг.", ["Технічний аудит: обхід, індексація, швидкість, мобільна версія, мікророзмітка, редіректи, дублі","Семантичне ядро та кластеризація запитів по сторінках","On-page правки: заголовки, структура, перелінкування, schema-розмітка","Контент-план і ТЗ на нові сторінки й статті","Локальне SEO: Google Business Profile та локальні каталоги","Етичне лінкбілдінг: профільні каталоги, партнерські сторінки, чернетки листів для digital PR","Щомісячний звіт із Search Console та аналітики"],
   ["Аудит і цілі: вивчаємо сайт, Search Console і конкурентів, погоджуємо цільові запити та метрики.","Правки: список завдань для вашого розробника або прямі зміни, якщо ви дасте доступ до CMS; кожна зміна є у звіті.","Контент: ТЗ і чернетки для сторінок, що відповідають реальним запитам, редагує й затверджує людина.","Щомісячний цикл: позиції, кліки й конверсії з ваших інструментів, що спрацювало, що робимо далі."],
   ["Гарантія позицій чи обіцянка дати виходу на перше місце","Купівля посилань, лінкфарми та приватні блог-мережі (PBN)","Масове автогенерування сторінок і дорвеї","Приховані тексти та інші прийоми, що порушують політику Google щодо спаму"]),
  "ru": ("SEO: аудит, оптимизация, ежемесячное сопровождение", "Техническое и on-page SEO, семантическое ядро, контент-карта и этичное линкбилдинг.", ["Технический аудит: обход, индексация, скорость, мобильная версия, микроразметка, редиректы, дубли","Семантическое ядро и кластеризация запросов по страницам","On-page правки: заголовки, структура, перелинковка, schema-разметка","Контент-план и ТЗ на новые страницы и статьи","Локальное SEO: Google Business Profile и локальные каталоги","Этичное линкбилдинг: профильные каталоги, партнёрские страницы, черновики писем для digital PR","Ежемесячный отчёт из Search Console и аналитики"],
   ["Аудит и цели: изучаем сайт, Search Console и конкурентов, согласуем целевые запросы и метрики.","Правки: список задач для вашего разработчика или прямые изменения, если вы дадите доступ к CMS; каждое изменение есть в отчёте.","Контент: ТЗ и черновики для страниц, отвечающих реальным запросам, редактирует и утверждает человек.","Ежемесячный цикл: позиции, клики и конверсии из ваших инструментов, что сработало, что делаем дальше."],
   ["Гарантия позиций или обещание даты выхода на первое место","Покупка ссылок, линкфермы и частные блог-сети (PBN)","Массовая автогенерация страниц и дорвеи","Скрытые тексты и другие приёмы, нарушающие политику Google о спаме"])}),
 ("content", (80, 2500, "a"), {
  "en": ("SEO content and copywriting", "Articles, category and product pages written for real queries and checked by an editor.", ["Keyword and intent research for each text","Brief, outline, article 1000-2000 words, meta tags, internal links","Product and category descriptions (EN, UA, RU, PL)","Fact check and human edit before delivery"], [], []),
  "ua": ("SEO-контент і копірайтинг", "Статті, сторінки категорій і товарів під реальні запити з редактурою.", ["Дослідження запитів і наміру для кожного тексту","ТЗ, структура, стаття 1000-2000 слів, мета-теги, перелінкування","Описи товарів і категорій (UA, RU, EN, PL)","Перевірка фактів і редактура людиною перед здачею"], [], []),
  "ru": ("SEO-контент и копирайтинг", "Статьи, страницы категорий и товаров под реальные запросы с редактурой.", ["Исследование запросов и интента для каждого текста","ТЗ, структура, статья 1000-2000 слов, мета-теги, перелинковка","Описания товаров и категорий (RU, UA, EN, PL)","Проверка фактов и редактура человеком перед сдачей"], [], [])}),
 ("paid", (350, 8000, "setup"), {
  "en": ("Paid ads: Google Ads and social targeting", "Setup and monthly management of search, shopping and social ad campaigns. You pay the platform.", ["Account structure, keyword research and negative keywords","Ad copy and creatives for Google Ads, Meta (Facebook and Instagram), TikTok, LinkedIn","Conversion tracking: GA4 events, Google Tag Manager, pixels","Audiences and retargeting","Weekly optimisation: bids, queries, creatives, budget split","Monthly report: spend, leads, cost per lead, what changes next"],
   ["Setup: we agree on goal, geography and daily budget, then build campaigns in your own ad account through an invitation with minimal rights.","Launch: a person checks tracking, ads and budget limits and you approve before anything goes live.","Optimisation: weekly review of queries, audiences and creatives; changes are logged.","Report: real numbers from the ad platform and your analytics, compared with the goal."],
   ["Paying for ads from our funds or holding your advertising budget","Promised cost per lead or sales volume","Cloaking, fake reviews, accounts of other people","Restricted categories that the platform policies do not allow"]),
  "ua": ("Платна реклама: Google Ads і таргет у соцмережах", "Налаштування й щомісячне ведення пошукових, товарних і соціальних кампаній. Бюджет платите майданчику ви.", ["Структура акаунту, добір ключових і мінус-слів","Тексти оголошень і креативи для Google Ads, Meta (Facebook та Instagram), TikTok, LinkedIn","Відстеження конверсій: події GA4, Google Tag Manager, піксель","Аудиторії та ретаргетинг","Щотижнева оптимізація: ставки, запити, креативи, розподіл бюджету","Місячний звіт: витрати, ліди, ціна ліда, що змінюємо далі"],
   ["Налаштування: погоджуємо мету, географію та денний бюджет, потім будуємо кампанії у вашому рекламному акаунті через запрошення з мінімальними правами.","Запуск: людина перевіряє відстеження, оголошення й ліміти бюджету, ви затверджуєте до того, як щось піде в ефір.","Оптимізація: щотижневий розбір запитів, аудиторій і креативів; зміни фіксуємо.","Звіт: реальні цифри з рекламного кабінету та вашої аналітики, порівняні з метою."],
   ["Оплата реклами з наших коштів або зберігання вашого рекламного бюджету","Обіцянка ціни ліда чи обсягу продажів","Клоакінг, фальшиві відгуки, чужі акаунти","Обмежені категорії, які не дозволяють правила майданчиків"]),
  "ru": ("Платная реклама: Google Ads и таргет в соцсетях", "Настройка и ежемесячное ведение поисковых, товарных и социальных кампаний. Бюджет платите площадке вы.", ["Структура аккаунта, подбор ключевых и минус-слов","Тексты объявлений и креативы для Google Ads, Meta (Facebook и Instagram), TikTok, LinkedIn","Отслеживание конверсий: события GA4, Google Tag Manager, пиксель","Аудитории и ретаргетинг","Еженедельная оптимизация: ставки, запросы, креативы, распределение бюджета","Месячный отчёт: расходы, лиды, цена лида, что меняем дальше"],
   ["Настройка: согласуем цель, географию и дневной бюджет, затем строим кампании в вашем рекламном аккаунте через приглашение с минимальными правами.","Запуск: человек проверяет отслеживание, объявления и лимиты бюджета, вы утверждаете до того, как что-то пойдёт в эфир.","Оптимизация: еженедельный разбор запросов, аудиторий и креативов; изменения фиксируем.","Отчёт: реальные цифры из рекламного кабинета и вашей аналитики, сравнённые с целью."],
   ["Оплата рекламы из наших средств или хранение вашего рекламного бюджета","Обещание цены лида или объёма продаж","Клоакинг, фальшивые отзывы, чужие аккаунты","Ограниченные категории, которые не разрешают правила площадок"])}),
 ("smm", (400, 12000, "m"), {
  "en": ("Social media management", "Content plan, posts and visuals for Instagram, Facebook, Telegram, LinkedIn and TikTok scripts.", ["Content plan by rubrics, 12 to 20 posts a month","Texts and promo visuals made to your brand colours","Hashtag and posting-time research from public data","Comment and message reply drafts for your approval","Telegram channel setup and organic growth plan","Monthly report: reach, engagement, followers, link clicks"],
   ["Intake: audience, tone, rubrics and what you do not want to publish.","Plan: a monthly calendar you approve.","Production: posts and visuals are drafted by AI agents, edited by a person and sent to you for approval or published through a scheduler with your access.","Report: real metrics from the platforms and what we change."],
   ["Bought followers, likes, comments or bot engagement","Mass following and spam messages","Fake accounts and fake reviews","Posting without your approval"]),
  "ua": ("SMM: ведення соцмереж", "Контент-план, пости й візуали для Instagram, Facebook, Telegram, LinkedIn та сценарії для TikTok.", ["Контент-план за рубриками, 12-20 постів на місяць","Тексти й промо-візуали у кольорах вашого бренду","Підбір хештегів і часу публікацій за відкритими даними","Чернетки відповідей на коментарі й повідомлення для вашого схвалення","Запуск Telegram-каналу та план органічного росту","Місячний звіт: охоплення, залученість, підписники, кліки по посиланнях"],
   ["Збір вводних: аудиторія, тон, рубрики та що ви не хочете публікувати.","План: місячний календар, який ви затверджуєте.","Виробництво: пости й візуали готують AI-агенти, редагує людина, ви схвалюєте або ми публікуємо через планувальник із вашим доступом.","Звіт: реальні метрики з майданчиків і що ми змінюємо."],
   ["Накрутка підписників, лайків, коментарів і ботів","Масфоловінг і спам-розсилки","Фейкові акаунти та відгуки","Публікація без вашого схвалення"]),
  "ru": ("SMM: ведение соцсетей", "Контент-план, посты и визуалы для Instagram, Facebook, Telegram, LinkedIn и сценарии для TikTok.", ["Контент-план по рубрикам, 12-20 постов в месяц","Тексты и промо-визуалы в цветах вашего бренда","Подбор хештегов и времени публикаций по открытым данным","Черновики ответов на комментарии и сообщения для вашего одобрения","Запуск Telegram-канала и план органического роста","Месячный отчёт: охват, вовлечённость, подписчики, клики по ссылкам"],
   ["Сбор вводных: аудитория, тон, рубрики и что вы не хотите публиковать.","План: месячный календарь, который вы утверждаете.","Производство: посты и визуалы готовят AI-агенты, редактирует человек, вы одобряете или мы публикуем через планировщик с вашим доступом.","Отчёт: реальные метрики с площадок и что мы меняем."],
   ["Накрутка подписчиков, лайков, комментариев и ботов","Масфолловинг и спам-рассылки","Фейковые аккаунты и отзывы","Публикация без вашего одобрения"])}),
 ("analytics", (250, 6000, ""), {
  "en": ("Web analytics: GA4, Tag Manager, dashboards", "So you can see which channel brings leads and money.", ["GA4 and Google Tag Manager setup, key events and conversions","Search Console linked, UTM scheme for every channel","Looker Studio dashboard: traffic, leads, cost per channel","End-to-end tracking plan (form, call, CRM fields) where your tools allow it"], [], []),
  "ua": ("Веб-аналітика: GA4, Tag Manager, дашборди", "Щоб ви бачили, який канал приносить ліди й гроші.", ["Налаштування GA4 і Google Tag Manager, ключові події та конверсії","Підключення Search Console, схема UTM для кожного каналу","Дашборд у Looker Studio: трафік, ліди, вартість за каналами","План наскрізної аналітики (форма, дзвінок, поля CRM), якщо дозволяють ваші інструменти"], [], []),
  "ru": ("Веб-аналитика: GA4, Tag Manager, дашборды", "Чтобы вы видели, какой канал приносит лиды и деньги.", ["Настройка GA4 и Google Tag Manager, ключевые события и конверсии","Подключение Search Console, схема UTM для каждого канала","Дашборд в Looker Studio: трафик, лиды, стоимость по каналам","План сквозной аналитики (форма, звонок, поля CRM), если позволяют ваши инструменты"], [], [])}),
 ("email", (300, 7000, ""), {
  "en": ("Email marketing and retention", "Welcome, abandoned cart and re-engagement sequences, plus newsletter templates.", ["Audience segments and sequence map","Copy for 5 to 8 emails per sequence, subject line variants","Templates for your email service (Mailchimp, MailerLite, Brevo, SendPulse)","Compliance check: consent, unsubscribe, sender data"], [], []),
  "ua": ("Email-маркетинг і утримання клієнтів", "Вітальні, «покинутий кошик» і реактиваційні ланцюжки та шаблони розсилок.", ["Сегменти аудиторії та схема ланцюжка","Тексти 5-8 листів у ланцюжку, варіанти тем","Шаблони для вашого сервісу (Mailchimp, MailerLite, Brevo, SendPulse)","Перевірка відповідності: згода, відписка, дані відправника"], [], []),
  "ru": ("Email-маркетинг и удержание клиентов", "Приветственные, «брошенная корзина» и реактивационные цепочки и шаблоны рассылок.", ["Сегменты аудитории и схема цепочки","Тексты 5-8 писем в цепочке, варианты тем","Шаблоны для вашего сервиса (Mailchimp, MailerLite, Brevo, SendPulse)","Проверка соответствия: согласие, отписка, данные отправителя"], [], [])}),
 ("launch", (500, 8000, ""), {
  "en": ("Product launch and listings", "Directories, marketplaces, app and extension stores, Google Business and launch copy.", ["Listing copy and screenshots plan for each platform","Submission to relevant directories, marketplaces and local listings","Store listing optimisation (ASO) for apps and extensions","Launch announcement texts and creatives"], [], []),
  "ua": ("Запуск продукту та розміщення", "Каталоги, маркетплейси, магазини застосунків і розширень, Google Business і тексти запуску.", ["Тексти лістингів і план скріншотів для кожного майданчика","Подання до профільних каталогів, маркетплейсів і локальних довідників","Оптимізація сторінки в сторах (ASO) для застосунків і розширень","Тексти анонсу запуску й креативи"], [], []),
  "ru": ("Запуск продукта и размещение", "Каталоги, маркетплейсы, магазины приложений и расширений, Google Business и тексты запуска.", ["Тексты листингов и план скриншотов для каждой площадки","Подача в профильные каталоги, маркетплейсы и локальные справочники","Оптимизация страницы в сторах (ASO) для приложений и расширений","Тексты анонса запуска и креативы"], [], [])}),
 ("outreach", (450, 9000, ""), {
  "en": ("B2B outreach and lead lists", "Leads from public sources and personalised draft emails. Sending only with your consent and from your domain.", ["Ideal customer profile and lead list from public sources","Personalised email drafts and 3-step follow-up sequence","Compliance notes: consent, opt-out, local rules","Reply tracking sheet"], [], []),
  "ua": ("B2B-аутріч і ліст лідів", "Ліди з відкритих джерел і персоналізовані чернетки листів. Надсилання лише за вашою згодою та з вашого домену.", ["Профіль ідеального клієнта й список лідів із відкритих джерел","Персоналізовані чернетки листів і ланцюжок із 3 нагадувань","Нотатки щодо відповідності: згода, відписка, місцеві правила","Таблиця обліку відповідей"], [], []),
  "ru": ("B2B-аутрич и лист лидов", "Лиды из открытых источников и персонализированные черновики писем. Отправка только с вашего согласия и с вашего домена.", ["Профиль идеального клиента и список лидов из открытых источников","Персонализированные черновики писем и цепочка из 3 напоминаний","Заметки о соответствии: согласие, отписка, местные правила","Таблица учёта ответов"], [], [])}),
 ("creatives", (200, 4000, ""), {
  "en": ("Ad creatives and campaign landing page", "Set of 10 creatives from 200 USD; a campaign landing page (copy and layout) from 600 USD.", ["10 banner or social creatives in the sizes you need","Ad texts in 2 to 3 variants for testing","Landing page copy and a responsive layout (HTML) tied to one campaign goal","Handover files and a short usage guide"], [], []),
  "ua": ("Рекламні креативи та лендинг під кампанію", "Набір із 10 креативів від 4 000 грн; лендинг під кампанію (текст і верстка) від 15 000 грн.", ["10 банерів чи соціальних креативів у потрібних розмірах","Тексти оголошень у 2-3 варіантах для тестування","Тексти лендингу й адаптивна верстка (HTML) під одну мету кампанії","Файли для передачі та коротка інструкція"], [], []),
  "ru": ("Рекламные креативы и лендинг под кампанию", "Набор из 10 креативов от 4 000 грн; лендинг под кампанию (текст и вёрстка) от 15 000 грн.", ["10 баннеров или социальных креативов в нужных размерах","Тексты объявлений в 2-3 вариантах для тестирования","Тексты лендинга и адаптивная вёрстка (HTML) под одну цель кампании","Файлы для передачи и краткая инструкция"], [], [])}),
]
SEP = {"seo", "paid", "smm"}  # услуги с отдельной страницей

def path(lang, sid=None):
    return PREFIX[lang] + (sid + "/" if sid else "")

def rel(frm, to):
    # относительная ссылка между страницами сайта
    return "../" * frm.count("/") + to

def fmt_prices(sid, usd, uah, unit, ui, lang):
    sfx = {"m": " " + ui["month"], "a": " " + ui["art"]}.get(unit, "")
    h = f"{uah:,}".replace(",", " ")
    if sid == "paid":  # настройка + ведение
        return f"{usd} + 300\u00a0{ui['month']}", f"{h} + 7\u00a0000\u00a0{ui['month']}"
    return f"{usd}{sfx}", f"{h}{sfx}"

def lang_links(cur, sid=None):
    names = {"en": "English", "ua": "Українська", "ru": "Русский"}
    return " · ".join(f'<a href="{SITE}{path(l, sid)}" hreflang="{HL[l]}">{names[l]}</a>' if l != cur else f"<b>{names[l]}</b>" for l in LANGS)

def head_tags(sid):
    h = "".join(f'<link rel="alternate" hreflang="{HL[l]}" href="{SITE}{path(l, sid)}">' for l in LANGS)
    return h + f'<link rel="alternate" hreflang="x-default" href="{SITE}{path("en", sid)}">'

def form(lang, ui, pg):
    opts = "".join(f'<option value="{s[2][lang][0]}">{s[2][lang][0]}</option>' for s in S)
    subj = f"{NAME} brief"
    return f"""<h2 id="brief">{ui['form']}</h2>
<form id="rw-form" class="card cta" onsubmit="return false">
<p><label>{ui['f_name']}<input id="rw-n" autocomplete="name"></label></p>
<p><label>{ui['f_contact']}<input id="rw-c" autocomplete="email"></label></p>
<p><label>{ui['f_svc']}<select id="rw-s">{opts}</select></label></p>
<p><label>{ui['f_site']}<input id="rw-u" type="url" placeholder="https://"></label></p>
<p><label>{ui['f_goal']}<textarea id="rw-g" rows="4"></textarea></label></p>
<p><button type="button" id="rw-b">{ui['f_btn']}</button> <a id="rw-gh" href="https://github.com/extezzu/webtools/issues/new?title={NAME}%20brief">{ui['f_alt']}</a></p>
<p class="muted">{ui['f_note']} {MAIL}</p></form>
<script>(function(){{var $=function(i){{return document.getElementById(i)}};function body(){{return ["Name: "+$("rw-n").value,"Contact: "+$("rw-c").value,"Service: "+$("rw-s").value,"Site: "+$("rw-u").value,"Goal, deadline, budget: "+$("rw-g").value].join("\\n")}}
$("rw-b").onclick=function(){{location.href="mailto:{MAIL}?subject="+encodeURIComponent("{subj}")+"&body="+encodeURIComponent(body())}};
$("rw-gh").onclick=function(){{this.href="https://github.com/extezzu/webtools/issues/new?title="+encodeURIComponent("{subj}")+"&body="+encodeURIComponent(body())}};}})();</script>"""

def li(items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

DEMO = {
 "en": [("Nordbean Coffee (demo)", "Launch plan: presence audit, 30-day content calendar, 5 promo creatives, list of directories."), ("Kvitka Studio (demo, UA)", "Local promotion: Google Business, Instagram and Telegram plan, flyer for an offline event, copy in Ukrainian."), ("LedgerLeaf (demo SaaS)", "SEO audit sample with 12 findings, three draft articles and 20 public-source leads.")],
 "ua": [("Nordbean Coffee (демо)", "План запуску: аудит присутності, контент-календар на 30 днів, 5 промо-креативів, список каталогів."), ("Kvitka Studio (демо, UA)", "Локальне просування: Google Business, план Instagram і Telegram, флаєр для офлайн-події, тексти українською."), ("LedgerLeaf (демо SaaS)", "Приклад SEO-аудиту з 12 знахідками, три чернетки статей і 20 лідів із відкритих джерел.")],
 "ru": [("Nordbean Coffee (демо)", "План запуска: аудит присутствия, контент-календарь на 30 дней, 5 промо-креативов, список каталогов."), ("Kvitka Studio (демо, UA)", "Локальное продвижение: Google Business, план Instagram и Telegram, флаер для офлайн-события, тексты на украинском."), ("LedgerLeaf (демо SaaS)", "Пример SEO-аудита с 12 находками, три черновика статей и 20 лидов из открытых источников.")],
}

def hub(lang):
    ui = UI[lang]; pth = path(lang)
    order = ("uah", "usd") if lang != "en" else ("usd", "uah")
    rows = ""
    for sid, (usd, uah, unit), tx in S:
        name, lead = tx[lang][0], tx[lang][1]
        u, h = fmt_prices(sid, usd, uah, unit, ui, lang)
        nm = f'<a href="{rel(pth, path(lang, sid))}">{name}</a>' if sid in SEP else name
        cells = {"usd": u, "uah": h}
        rows += f'<tr id="{sid}"><td><b>{nm}</b></td><td>{lead}</td><td>{cells[order[0]]}</td><td>{cells[order[1]]}</td></tr>'
    c = ui["col"]
    sections = ""
    for sid, pr, tx in S:
        sections += f'<div class="card" id="d-{sid}"><h3>{tx[lang][0]}</h3>{li(tx[lang][2])}' + (f'<p><a href="{rel(pth, path(lang, sid))}">{ui["more"]}</a></p>' if sid in SEP else "") + "</div>"
    demo = "".join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in DEMO[lang])
    body = f"""<h1>{ui['h1']}</h1><p class="muted">{ui['other']}: {lang_links(lang)}</p>
<p>{ui['intro']}</p>
<div class="card cta"><b>{ui['ask']}.</b> <a href="#brief">{ui['form']}</a>. {ui['status']}</div>
<h2>{ui['svc']}</h2><p class="muted">{ui['svc_note']}</p>
<table><tr><th>{c[0]}</th><th>{c[1]}</th><th>{c[2] if lang=='en' else c[2]}</th><th>{c[3]}</th></tr>{rows}</table>
<p>{ui['offline']}</p><p>{ui['pay']}</p>
<div class="grid">{sections}</div>
<h2>{ui['how']}</h2><ol>{''.join(f'<li>{x}</li>' for x in ui['steps'])}</ol>
<h2>{ui['about']}</h2><p>{ui['about_t']}</p>
<h2>{ui['rules']}</h2>{li(ui['rl'])}
{form(lang, ui, pth)}
<h2>{ui['demo']}</h2><p class="muted">{ui['demo_note']}</p><div class="grid">{demo}</div>"""
    t = {"en": f"{NAME}: SEO, ads, social media and content agency, prices from 200 USD", "ua": f"{NAME}: SEO, реклама, SMM і контент, ціни від 4 000 грн", "ru": f"{NAME}: SEO, реклама, SMM и контент, цены от 4 000 грн"}[lang]
    d = {"en": "Reachwell is an AI-assisted promotion agency: SEO, Google Ads and social ads, SMM, content, analytics, email, launches and outreach. Public prices, AI use disclosed.", "ua": "Reachwell, AI-агенція просування: SEO, Google Ads і таргет, SMM, контент, аналітика, email, запуски та аутріч. Відкриті ціни, використання ШІ розкрито.", "ru": "Reachwell, AI-агентство продвижения: SEO, Google Ads и таргет, SMM, контент, аналитика, email, запуски и аутрич. Открытые цены, использование ИИ раскрыто."}[lang]
    return {"title": t, "desc": d, "path": pth, "lang": HL[lang], "head": head_tags(None), "body": body}

def service(lang, entry):
    sid, (usd, uah, unit), tx = entry
    ui = UI[lang]; pth = path(lang, sid)
    name, lead, incl, steps, nope = tx[lang]
    u, h = fmt_prices(sid, usd, uah, unit, ui, lang)
    cur = f"{h} грн / {u} USD" if lang != "en" else f"{u} USD / {h} UAH"
    body = f"""<h1>{name}</h1><p class="muted">{ui['other']}: {lang_links(lang, sid)}</p>
<p>{lead}</p>
<div class="card cta"><b>{ui['col'][2].split(',')[0]}:</b> {cur}. {ui['svc_note']} <a href="{rel(pth, path(lang))}#brief">{ui['ask']}</a></div>
<h2>{ui['incl']}</h2>{li(incl)}
<h2>{ui['stp']}</h2><ol>{''.join(f'<li>{x}</li>' for x in steps)}</ol>
<h2>{ui['nope']}</h2>{li(nope)}
<p>{ui['about_t']}</p>
<p><a href="{rel(pth, path(lang))}">{ui['back']}</a></p>"""
    suffix = {"en": f"{NAME}, prices and process", "ua": f"{NAME}, ціни та процес", "ru": f"{NAME}, цены и процесс"}[lang]
    return {"title": f"{name} | {suffix}", "desc": f"{lead} {cur}.", "path": pth, "lang": HL[lang], "head": head_tags(sid), "body": body}

PAGES = [hub(l) for l in LANGS]
for entry in S:
    if entry[0] in SEP:
        PAGES += [service(l, entry) for l in LANGS]
