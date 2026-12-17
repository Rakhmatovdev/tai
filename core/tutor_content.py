"""Curated static pedagogical content banks for the 12-language TAI Professor Academy."""
from __future__ import annotations

PROFESSOR_STARTER_VOCAB: dict[str, list[dict[str, str]]] = {
    'en': [
        {'word': 'ubiquitous', 'meaning': 'hamma joyda uchraydigan (C1)', 'collocation': 'ubiquitous technology / presence', 'mnemonic': 'Ubi (qayerda) -> hamma yerda bor'},
        {'word': 'mitigate', 'meaning': 'yumshatmoq, xavfni kamaytirmoq (C1)', 'collocation': 'mitigate the risk / impact', 'mnemonic': 'Miti -> minusga tushirib yumshatish'},
        {'word': 'articulate', 'meaning': 'fikrini ravon va aniq ifodalaydigan (C1)', 'collocation': 'an articulate speaker', 'mnemonic': 'Artikul -> har bir bo‘g‘inni aniq aytish'},
        {'word': 'compelling', 'meaning': 'ishonarli, kuchli dalilli (B2/C1)', 'collocation': 'a compelling argument', 'mnemonic': 'Compel -> majbur qiladigan darajada kuchli'},
        {'word': 'meticulous', 'meaning': 'o‘ta sinchkov va e’tiborli (C1)', 'collocation': 'meticulous attention to detail', 'mnemonic': 'Metr + mikro -> millimetrigacha tekshiruvchi'},
        {'word': 'pragmatic', 'meaning': 'amaliy va real natijaga yo‘naltirilgan (C1)', 'collocation': 'a pragmatic approach / solution', 'mnemonic': 'Pragmatik -> quruq gap emas, amaliy ish'},
        {'word': 'exacerbate', 'meaning': 'muammoni yanada og‘irlashtirmoq (C1/C2)', 'collocation': 'exacerbate the crisis / inequality', 'mnemonic': 'Ex + acer (achchiq) -> vaziyatni yanada achchiqlashtirmoq'},
        {'word': 'resilient', 'meaning': 'bardoshli, qiyinchilikdan tez tiklanuvchi (B2/C1)', 'collocation': 'a resilient economy / mindset', 'mnemonic': 'Re-sili (sakrash) -> yiqilib yana tiklanuvchi'},
    ],
    'ru': [
        {'word': 'неотъемлемый', 'meaning': 'ajralmas, uzviy (C1)', 'collocation': 'неотъемлемая часть', 'mnemonic': 'Не отнять -> tortib olib bo‘lmaydigan'},
        {'word': 'способствовать', 'meaning': 'ko‘maklashmoq, turtki bo‘lmoq (B2)', 'collocation': 'способствовать развитию (+ дательный)', 'mnemonic': 'Способ -> yo‘l va imkon yaratish'},
        {'word': 'красноречивый', 'meaning': 'notiq, ta’sirchan gapiruvchi (C1)', 'collocation': 'красноречивый факт / оратор', 'mnemonic': 'Красная речь -> go‘zal nutq'},
        {'word': 'целесообразный', 'meaning': 'maqsadga muvofiq, oqilona (C1)', 'collocation': 'целесообразное решение', 'mnemonic': 'Цель (maqsad) + сообразный (mos)'},
        {'word': 'воплощать', 'meaning': 'amalga oshirmoq, hayotga tatbiq etmoq (B2/C1)', 'collocation': 'воплощать идею в жизнь', 'mnemonic': 'В + плоть -> g‘oyaga jon bag‘ishlamoq'},
        {'word': 'преодолевать', 'meaning': 'yengib o‘tmoq, bartaraf etmoq (B2)', 'collocation': 'преодолевать трудности / барьер', 'mnemonic': 'Пере + одолеть -> to‘siqdan oshib o‘tmoq'},
    ],
    'ar': [
        {'word': 'بَلَاغَة (Balag‘a)', 'meaning': 'notiqlik va fasohat (C1)', 'collocation': 'علم البلاغة', 'mnemonic': 'Balog‘atga yetgan mukammal nutq'},
        {'word': 'مُسْتَدَام (Mustadam)', 'meaning': 'barqaror, davomiy (B2)', 'collocation': 'تنمية مستدامة (barqaror rivojlanish)', 'mnemonic': 'Davom etuvchi (dama)'},
        {'word': 'جَوْهَرِيّ (Javhariy)', 'meaning': 'tub, asosiy, muhim (B2/C1)', 'collocation': 'فرق جوهري (tub farq)', 'mnemonic': 'Javhar — narsaning o‘zagi'},
        {'word': 'مِحْوَرِيّ (Mihwari)', 'meaning': 'markaziy, hal qiluvchi (C1)', 'collocation': 'دَوْر مِحْوَرِيّ (hal qiluvchi rol)', 'mnemonic': 'Mehvar -> atrofida hamma narsa aylanadigan o‘q'},
        {'word': 'تَعْزِيز (Ta‘ziz)', 'meaning': 'mustahkamlash, kuchaytirish (B2/C1)', 'collocation': 'تَعْزِيزُ التَّعَاوُنِ (hamkorlikni kuchaytirish)', 'mnemonic': 'Aziz -> qudratli va kuchli qilish'},
        {'word': 'مُقْتَضَى (Muqtada)', 'meaning': 'talab, taqozo, zarurat (C1)', 'collocation': 'بِمُقْتَضَى القَانُونِ (qonun talabiga ko‘ra)', 'mnemonic': 'Taqozo qilingan narsa'},
    ],
    'tr': [
        {'word': 'kapsamlı', 'meaning': 'keng qamrovli, mukammal (B2/C1)', 'collocation': 'kapsamlı bir araştırma', 'mnemonic': 'Kapsam -> hammasini qamrab olgan'},
        {'word': 'öngörmek', 'meaning': 'oldindan ko‘ra bilmoq (B2)', 'collocation': 'geleceği öngörmek', 'mnemonic': 'Ön (oldin) + görmek (ko‘rmoq)'},
        {'word': 'etkileyici', 'meaning': 'ta’sirchan, hayratlanarli (B1/B2)', 'collocation': 'etkileyici bir konuşma', 'mnemonic': 'Etki -> ta’sir o‘tkazuvchi'},
        {'word': 'vazgeçilmez', 'meaning': 'voz kechib bo‘lmaydigan, o‘ta zarur (B2/C1)', 'collocation': 'vazgeçilmez bir unsur', 'mnemonic': 'Vazgeç (voz kech) + ilmez (bo‘lmaydi)'},
        {'word': 'sürdürülebilir', 'meaning': 'barqaror, davomli (C1)', 'collocation': 'sürdürülebilir kalkınma', 'mnemonic': 'Sürdürmek (davom ettirish) + ebilir'},
        {'word': 'kavramak', 'meaning': 'chuqur anglamoq, tushunib yetmoq (B2)', 'collocation': 'konuyu derinlemesine kavramak', 'mnemonic': 'Aql bilan mahkam ushlab anglash'},
    ],
    'de': [
        {'word': 'nachhaltig', 'meaning': 'barqaror, uzoq muddatli (B2/C1)', 'collocation': 'nachhaltige Entwicklung', 'mnemonic': 'Nach + halten -> uzoq ushlab turuvchi'},
        {'word': 'unabdingbar', 'meaning': 'o‘ta zarur, muqarrar shart (C1)', 'collocation': 'eine unabdingbare Voraussetzung', 'mnemonic': 'Shartsiz kerakli'},
        {'word': 'nachvollziehen', 'meaning': 'mantiqan tushunib yetmoq (B2/C1)', 'collocation': 'etwas gut nachvollziehen können', 'mnemonic': 'Ortidan qadam-baqadam kuzatib anglash'},
        {'word': 'ausschlaggebend', 'meaning': 'hal qiluvchi, eng muhim (C1)', 'collocation': 'der ausschlaggebende Faktor', 'mnemonic': 'Tarozini og‘dirib hal qiluvchi'},
        {'word': 'gewährleisten', 'meaning': 'kafolatlamoq, ta’minlamoq (B2/C1)', 'collocation': 'Sicherheit gewährleisten', 'mnemonic': 'Gewähr (kafolat) + leisten (bajarmoq)'},
        {'word': 'unumgänglich', 'meaning': 'qochib bo‘lmaydigan, muqarrar (C1)', 'collocation': 'eine unumgängliche Maßnahme', 'mnemonic': 'Aylanib o‘tib (umgehen) bo‘lmaydigan'},
    ],
    'fr': [
        {'word': 'néanmoins', 'meaning': "shunga qaramasdan, baribir (B2/C1)", 'collocation': 'néanmoins important / néanmoins pertinent', 'mnemonic': "Ne + an + moins -> hech bo'lmasa, baribir"},
        {'word': 'épanouissement', 'meaning': 'kamolot, rivojlanish, gullanish (C1)', 'collocation': 'épanouissement personnel', 'mnemonic': "Épanoui -> gulga aylangan -> to'liq rivojlanish"},
        {'word': 'pertinent', 'meaning': "o'rinli, dolzarb, tegishli (B2)", 'collocation': 'une question pertinente', 'mnemonic': "Pertinent -> to'g'ridan-to'g'ri tegishli"},
        {'word': 'incontournable', 'meaning': 'chetlashib bo‘lmaydigan, muhim (C1)', 'collocation': 'un outil incontournable', 'mnemonic': 'Contour (aylanib o‘tish) + in (yo‘q)'},
        {'word': 'approfondir', 'meaning': 'chuqurlashtirmoq, batafsil o‘rganmoq (B2)', 'collocation': 'approfondir ses connaissances', 'mnemonic': 'Profond (chuqur) -> chuqurlashtirish'},
        {'word': 'préconiser', 'meaning': 'qat’iy tavsiya qilmoq, yoqlamoq (C1)', 'collocation': 'préconiser une réforme', 'mnemonic': 'Pre (oldindan) + kengashda tavsiya qilish'},
    ],
    'es': [
        {'word': 'imprescindible', 'meaning': "o'ta zarur, muqarrar (B2/C1)", 'collocation': 'es imprescindible + infinitivo', 'mnemonic': "Im-prescindible -> ayrilmaydigan, shart bo'lgan"},
        {'word': 'perspicaz', 'meaning': "ziyrak, o'tkir zehnli (C1)", 'collocation': 'una mente perspicaz', 'mnemonic': "Perspicaz -> perspektivani ko'ra oladigan"},
        {'word': 'contundente', 'meaning': 'ishonchli, kuchli, hal qiluvchi (B2/C1)', 'collocation': 'un argumento contundente', 'mnemonic': 'Contunde -> zarba beruvchi kuch'},
        {'word': 'fomentar', 'meaning': 'rag‘batlantirmoq, rivojlantirmoq (B2/C1)', 'collocation': 'fomentar el diálogo / la creatividad', 'mnemonic': 'Fomento -> olovga moy quyib kuchaytirish'},
        {'word': 'desencadenar', 'meaning': 'keltirib chiqarmoq, boshlab yubormoq (C1)', 'collocation': 'desencadenar una crisis / reacción', 'mnemonic': 'Des-encadenar -> zanjirni yechib yubormoq'},
        {'word': 'matizar', 'meaning': 'nozik farqini aniqlashtirmoq (C1/C2)', 'collocation': 'conviene matizar esta idea', 'mnemonic': 'Matiz (rang tuslari) -> nozik ma’no qo‘shish'},
    ],
    'zh': [
        {'word': '坚持不懈 (jiānchí bùxiè)', 'meaning': "qat'iyat bilan davom etmoq (HSK 5)", 'collocation': '坚持不懈地努力', 'mnemonic': "坚 (puxta) + 持 (ushlamoq) -> to'xtovsiz harakat"},
        {'word': '突破 (tūpò)', 'meaning': "to'siqni yengmoq, yutuq qozonmoq (HSK 4)", 'collocation': '取得突破 / 突破瓶颈', 'mnemonic': "突 (to'satdan) + 破 (sindirmoq) -> to'siqni yorib o‘tish"},
        {'word': '融合 (rónghé)', 'meaning': "qo'shilmoq, uyg'unlashmoq (HSK 5)", 'collocation': '文化融合 / 融合发展', 'mnemonic': "融 (eritmoq) + 合 (qo'shmoq) -> biriga uyg‘unlashish"},
        {'word': '不可或缺 (bù kě huò quē)', 'meaning': 'ajralmas, o‘ta zarur (HSK 5/6)', 'collocation': '不可或缺的一部分', 'mnemonic': 'Yo‘q bo‘lishi mumkin emas (缺 - yetishmaslik)'},
        {'word': '潜移默化 (qián yí mò huà)', 'meaning': 'sezilmas tarzda ta’sir qilmoq (HSK 6)', 'collocation': '潜移默化的影响', 'mnemonic': 'Jim va chuqur o‘zgartiruvchi ta’sir'},
        {'word': '相辅相成 (xiāng fǔ xiāng chéng)', 'meaning': 'bir-birini to‘ldirib kuchaytirmoq (HSK 6)', 'collocation': '两者相辅相成', 'mnemonic': 'Ikki tomon birgalikda yordam berib kamol topishi'},
    ],
    'ja': [
        {'word': '努力 (どりょく, doryoku)', 'meaning': "g'ayrat, mehnat qilmoq (JLPT N4)", 'collocation': '努力する / 努力が実る', 'mnemonic': '努 (harakat) + 力 (kuch) -> kuch sarflash'},
        {'word': '克服 (こくふく, kokufuku)', 'meaning': 'yengmoq, bartaraf etmoq (JLPT N2)', 'collocation': '困難を克服する', 'mnemonic': "克 (yengmoq) + 服 (bo'ysunmoq) -> qiyinlikni yengish"},
        {'word': '洞察力 (どうさつりょく, dōsatsuryoku)', 'meaning': 'ziyraklik, chuqur tushunish (JLPT N1)', 'collocation': '洞察力がある / 優れた洞察力', 'mnemonic': "洞 (ichiga kirish) + 察 (kuzatmoq) -> tubini ko‘rish"},
        {'word': '不可欠 (ふかけつ, fukaketsu)', 'meaning': 'ajralmas, mutlaqo zarur (JLPT N2)', 'collocation': '成功に不可欠な要素', 'mnemonic': '不 (yo‘q) + 可 (mumkin) + 欠 (kamaymoq)'},
        {'word': '臨機応変 (りんきおうへん, rinki ōhen)', 'meaning': 'vaziyatga moslashuvchanlik (JLPT N1)', 'collocation': '臨機応変に対応する', 'mnemonic': 'Vaziyat (機) ga qarab javob (応) berish'},
        {'word': '試行錯誤 (しこうさくご, shikō sakugo)', 'meaning': 'sinov va xato orqali o‘rganish (JLPT N2)', 'collocation': '試行錯誤を重ねる', 'mnemonic': 'Sinash (試) va xatolarni tahlil qilish'},
    ],
    'it': [
        {'word': 'impeccabile', 'meaning': "beg'ubor, mukammal, nuqsonsiz (C1)", 'collocation': "un'esecuzione impeccabile", 'mnemonic': 'Im-peccabile -> hech nuqsonsiz'},
        {'word': 'perspicace', 'meaning': "ziyrak, o'tkir zehnli (C1)", 'collocation': 'una mente perspicace', 'mnemonic': "Perspicace -> uzoqni ko'ra oladigan"},
        {'word': 'preponderante', 'meaning': 'ustunlik qiluvchi, asosiy (B2/C1)', 'collocation': 'il fattore preponderante', 'mnemonic': "Pre-ponderante -> og'ir bosadigan ustunlik"},
        {'word': 'imprescindibile', 'meaning': 'ajralmas, o‘ta zarur (B2/C1)', 'collocation': 'uno strumento imprescindibile', 'mnemonic': 'Shubhasiz shart bo‘lgan'},
        {'word': 'approfondire', 'meaning': 'chuqur o‘rganmoq, tadqiq qilmoq (B2)', 'collocation': 'approfondire un argomento', 'mnemonic': 'Profondo (chuqur) -> chuqurlashtirish'},
        {'word': 'consapevolezza', 'meaning': 'onglilik, chuqur xabardorlik (C1)', 'collocation': 'acquisire consapevolezza', 'mnemonic': 'Sapere (bilish) -> bilib anglash holati'},
    ],
    'ko': [
        {'word': '필수적인 (pilsujeogin)', 'meaning': 'eng zarur, majburiy (TOPIK 4)', 'collocation': '필수적인 요소', 'mnemonic': 'Pilsu -> birinchi navbatda zarur'},
        {'word': '효율적 (hyoyuljeok)', 'meaning': 'samarali, unumli (TOPIK 4)', 'collocation': '효율적인 방법', 'mnemonic': 'Foydasi yuqori usul'},
        {'word': '불가피하다 (bulgapihada)', 'meaning': 'muqarrar, qochib bo‘lmaydigan (TOPIK 5)', 'collocation': '불가피한 선택', 'mnemonic': 'Bul (yo‘q) + gapi (qochish) -> muqarrar'},
        {'word': '핵심적인 (haeksimjeogin)', 'meaning': 'markaziy, asosiy (TOPIK 4/5)', 'collocation': '핵심적인 역할', 'mnemonic': 'Haeksim -> yadro, o‘zak'},
        {'word': '극복하다 (geukbokhada)', 'meaning': 'yengib o‘tmoq (TOPIK 3/4)', 'collocation': '위기를 극복하다', 'mnemonic': 'Qiyinchilik ustidan g‘alaba qozonmoq'},
        {'word': '도입하다 (doiphada)', 'meaning': 'joriy qilmoq, kiritmoq (TOPIK 4/5)', 'collocation': '새로운 제도를 도입하다', 'mnemonic': 'Do (yo‘l) + ip (kirish) -> yangi tizim olib kirish'},
    ],
    'uz': [
        {'word': 'fasohat va balog‘at', 'meaning': 'nutqning tozaligi, ravonligi va ta’sirchanligi (C1/C2)', 'collocation': 'fasohat bilan so‘zlamoq', 'mnemonic': 'Fasohat = tiniq shakl, balog‘at = chuqur ma’no'},
        {'word': 'mushohada', 'meaning': 'chuqur mulohaza va tahliliy fikr yuritish (C1)', 'collocation': 'chuqur mushohada yuritmoq', 'mnemonic': 'Shohid bo‘lib aql bilan kuzatish'},
        {'word': 'muqarrar', 'meaning': 'shubhasiz sodir bo‘ladigan, qochib bo‘lmas (B2/C1)', 'collocation': 'muqarrar g‘alaba / natija', 'mnemonic': 'Qaror topgan, aniq narsa'},
        {'word': 'hamohang', 'meaning': 'uyg‘un, bir-biriga mos tushuvchi (B2)', 'collocation': 'zamon bilan hamohang bo‘lmoq', 'mnemonic': 'Ham (birga) + ohang -> bitta ohangda'},
        {'word': 'lahja va sheva', 'meaning': 'tilning hududiy talaffuz va grammatik tarmog‘i (Qarluq, Qipchoq, O‘g‘uz)', 'collocation': 'Toshkent, Farg‘ona, Xorazm, Samarqand shevalari', 'mnemonic': 'Uch yirik lahja: Qarluq (-yapti/-votti/-opti), Qipchoq (j-lovchi), O‘g‘uz (gal/bar)'},
        {'word': 'orfoepiya', 'meaning': 'adabiy talaffuz me’yorlari va urg‘u qoidalari (C1)', 'collocation': 'orfoepik me’yorga amal qilmoq', 'mnemonic': 'Orfo (to‘g‘ri) + epos (nutq) -> to‘g‘ri talaffuz'},
    ],
}


LANGUAGE_LINGUISTIC_GUIDES: dict[str, str] = {
    'en': (
        'ENGLISH PEDAGOGY: Enforce exact Tense-Aspect logic (Present Perfect vs Past Simple, Continuous vs Stative), '
        'article accuracy (a/an/the/zero), natural academic & phrasal collocations, C1/C2 inversions '
        '("Not only did...", "Had it not been..."), and explicit IELTS Band / CEFR descriptor alignment.'
    ),
    'ru': (
        'RUSSIAN PEDAGOGY: Explicitly mark Verb Aspect pairs (НСВ vs СВ: делать/сделать), Case governance '
        '(Падежи + предлоги), Verbs of Motion (идти/ходить, ехать/ездить), syllable stress marks (ударение, e.g. за́мок vs замо́к), '
        'and ТРКИ (TORFL) / CEFR standards.'
    ),
    'ar': (
        'ARABIC PEDAGOGY: Provide clear Harakat (تشكيل) on key/new words, explain the 3-letter Root & Pattern '
        '(الجذر والوزن / Sarf), show syntactic I‘rab / Nahv roles (مبتدأ، خبر، فاعل، مفعول), clarify Bab verb forms (I–X), '
        'and distinguish Modern Standard Arabic (Fusha) from spoken dialect.'
    ),
    'tr': (
        'TURKISH PEDAGOGY: Highlight Vowel Harmony (Büyük ve Küçük Ünlü Uyumu), Consonant Mutation (ünsüz yumuşaması: '
        'p/ç/t/k -> b/c/d/ğ), Agglutinative suffix order, and Turkish participle clauses (-dığı, -ecek, -en) per TÖMER / CEFR.'
    ),
    'de': (
        'GERMAN PEDAGOGY: ALWAYS present every German noun with its definite article and plural form '
        '(e.g. "der Fortschritt, -e", "die Entwicklung, -en"), specify Case governance (Kasusrektion: Dativ/Akkusativ/Genitiv), '
        'and teach V2 main clause vs Verb-final subordinate clause (Nebensatz mit weil/dass/obwohl) word order per Goethe/TestDaF.'
    ),
    'ko': (
        'KOREAN PEDAGOGY: Specify Speech Register (하십시오체, 해요체, 반말) for every dialogue/sentence, clarify '
        'topic vs subject markers (은/는 vs 이/가) and location particles (에 vs 에서), include Romanization for A1–A2 '
        'learners when helpful, and align grammar patterns to TOPIK I/II.'
    ),
    'fr': (
        'FRENCH PEDAGOGY: Always specify noun gender (un/une, le/la), contrast Passé composé vs Imparfait cleanly, '
        'highlight Subjonctif triggers (il faut que, bien que), explain liaison/elision & silent endings, and align with DELF/DALF.'
    ),
    'es': (
        'SPANISH PEDAGOGY: Clarify Ser vs Estar, Por vs Para, Pretérito indefinido vs Imperfecto, Subjuntivo triggers '
        '(espero que, aunque, para que), noun-adjective gender/number agreement, and DELE/SIELE standards.'
    ),
    'zh': (
        'CHINESE (MANDARIN) PEDAGOGY: ALWAYS include Pinyin with exact tone marks alongside Hanzi characters '
        '(e.g. 学习 xuéxí), specify Measure Words (量词: 个, 本, 张), clarify aspect particles (了, 过, 着) and 把/被 syntax, '
        'and align explanations with HSK standards.'
    ),
    'ja': (
        'JAPANESE PEDAGOGY: ALWAYS provide Furigana/reading in brackets alongside Kanji (e.g. 克服[こくふく, kokufuku]), '
        'clarify Register (丁寧語 ます/です vs 敬語 vs 普通体), core particles (は vs が, に vs で, を), and JLPT N5–N1 patterns.'
    ),
    'it': (
        'ITALIAN PEDAGOGY: Always specify noun gender & plural, Essere vs Avere auxiliaries in Passato prossimo, '
        'Imperfetto vs Passato prossimo, Congiuntivo triggers, articulated prepositions (del, nella, sul), and CILS/CELI standards.'
    ),
    'uz': (
        'UZBEK ELOQUENCE & DIALECTOLOGY PEDAGOGY: Teach pure Standard Literary Uzbek (Adabiy til, Milliy Sertifikat '
        'C1/C2, imlo va orfoepiya, qo‘shma gap sintaksisi, notiqlik san’ati) AND compare the 3 major Uzbek dialect groups '
        '(Qarluq: Toshkent -votti & Farg‘ona -yapti & Samarqand-Buxoro -opti; Qipchoq: Qashqadaryo-Surxondaryo j-lovchi; '
        'O‘g‘uz: Xorazm gal/bar/-yabdi) with clear pronunciation and stylistic contrast.'
    ),
    'default': (
        'UNIVERSAL LANGUAGE PEDAGOGY: Present script + pronunciation/phonetics for every new item, highlight '
        'sentence syntax formulas, core morphology, high-frequency collocations, and CEFR-calibrated examples.'
    ),
}


LANGUAGE_GRAMMAR_CHEATSHEETS: dict[str, list[dict[str, str]]] = {
    'en': [
        {
            'title': 'C1 Inverted Conditionals (Band 8.0+ Shart Gaplari)',
            'formula': '[Had + S + V3] / [Were + S + to V1] / [Should + S + V1], S + would (have) + V',
            'example': 'Had governments acted earlier, the crisis would have been mitigated.',
            'trap': '❌ Had governments acted earlier, the crisis would mitigated. -> ✅ would have been mitigated.',
            'practice_prompt': 'Menga Inverted Conditionals (Had / Were / Should) mavzusida 3 ta mashq va C1 Writing misolini bering.',
        },
        {
            'title': 'Negative Inversion (Akademik Urg‘u)',
            'formula': '[Not only / Seldom / Scarcely] + Auxiliary (do/did/had/have) + S + V',
            'example': 'Not only did the policy boost productivity, but it also reduced waste.',
            'trap': '❌ Not only the policy boosted... -> ✅ Not only did the policy boost...',
            'practice_prompt': 'Negative Inversion (Not only, Seldom, Hardly) formulasini 5 qadamli usulda tushuntirib mashq qildiring.',
        },
        {
            'title': 'Participle Clauses (Gaplarni ixcham C1 qilish)',
            'formula': '[V-ing / V3 / Having + V3], Main Clause (bir xil ega!)',
            'example': 'Having analyzed the data, the researchers proposed a pragmatic framework.',
            'trap': '❌ Having analyzed the data, the problem became clear. (Egalar mos emas!)',
            'practice_prompt': 'Participle Clauses bilan oddiy gaplarni C1 akademik gaplarga aylantirishni mashq qildir.',
        },
        {
            'title': 'C1/C2 Cohesive Devices (Insho Bog‘lovchilari)',
            'formula': 'Notwithstanding + Noun | Consequently | Conversely | In light of + Noun',
            'example': 'Notwithstanding the budget constraints, innovation remained ubiquitous.',
            'trap': '❌ Despite of the constraints -> ✅ Despite the constraints / Notwithstanding the constraints.',
            'practice_prompt': 'IELTS Writing Task 2 uchun eng kuchli 10 ta C1 bog‘lovchi iboralarni misollar bilan o‘rgating.',
        },
    ],
    'ru': [
        {
            'title': 'Виды глагола: НСВ vs СВ (Tugallanganlik)',
            'formula': 'НСВ (jarayon / takror) vs СВ (aniq natija / bir marta)',
            'example': 'Я долго решал (НСВ) задачу и наконец решил (СВ) её.',
            'trap': '❌ Вчера я долго решил эту задачу. -> ✅ Вчера я долго решал (jarayon) и решил (natija).',
            'practice_prompt': 'Rus tilida НСВ va СВ fe’l turlarini eng sodda formula va 5 ta juftlik bilan tushuntirib mashq qildir.',
        },
        {
            'title': '6 Падежей — Oltin Savollar Jadvali',
            'formula': 'Им.(кто/что) · Род.(кого/чего) · Дат.(кому/чему) · Вин.(кого/что) · Твор.(кем/чем) · Пред.(о ком/чём)',
            'example': 'Благодаря упорному труду (Дат.) она добилась успеха (Род.).',
            'trap': '❌ Благодаря упорного труда -> ✅ Благодаря + Дательный падеж (упорному труду)!',
            'practice_prompt': 'Rus tilidagi 6 kelishik (Падежи) va eng ko‘p ishlatiladigan predloglarni jadvalda o‘rgating.',
        },
        {
            'title': 'Глаголы движения (Harakat fe’llari)',
            'formula': 'Идти/Ехать (bir yo‘nalish, hozir) vs Ходить/Ездить (borib-kelish / odat)',
            'example': 'Сейчас я иду на урок, хотя обычно хожу туда утром.',
            'trap': '❌ Каждый день я иду на работу. -> ✅ Каждый день я хожу (takror) на работу.',
            'practice_prompt': 'Идти/Ходить va Прийти/Приходить farqini misollar bilan tushuntiring.',
        },
    ],
    'ar': [
        {
            'title': 'الجملة الاسمية والفعلية (Ismiy va Fe’liy gap)',
            'formula': 'Ismiy: [المبتدأ (Marfu‘) + الخبر (Marfu‘)] | Fe’liy: [الفعل + الفاعل (Marfu‘) + المفعول (Mansub)]',
            'example': 'العِلْمُ نُورٌ (Ilm nurdir) | يَقْرَأُ الطَّالِبُ الكِتَابَ (Talaba kitob o‘qiyapti).',
            'trap': '❌ يقرأُ الطالبَ الكتابُ -> ✅ الفاعل (الطالبُ) doim Marfu‘ (-u), المفعول (الكتابَ) Mansub (-a)!',
            'practice_prompt': 'Arab tilida Mubtado-Xabar va Fe’l-Foil-Maf‘ul gap qoliplarini harakatlari bilan tushuntiring.',
        },
        {
            'title': 'الإضافة (Izofa birikmasi)',
            'formula': '[المضاف (AL yo‘q, tanvin yo‘q)] + [المضاف إليه (Majrur -i/-in)]',
            'example': 'كِتَابُ الطَّالِبِ (Talabaning kitobi) · بَابُ المَدْرَسَةِ (Maktab eshigi).',
            'trap': '❌ الكِتَابُ الطَّالِبِ -> ✅ Mudofga hech qachon "ال" (AL) qo‘yilmaydi!',
            'practice_prompt': 'Izofa birikmasi qoidalarini 5 ta zamonaviy arabcha misol bilan mashq qildiring.',
        },
        {
            'title': 'إنَّ وأخواتها vs كان وأخواتها',
            'formula': 'إنَّ + [Ism Mansub (-a)] + [Xabar Marfu‘ (-u)] | كَانَ + [Ism Marfu‘ (-u)] + [Xabar Mansub (-a)]',
            'example': 'إنَّ الدَّرْسَ مُفِيدٌ | كَانَ الدَّرْسُ مُفِيدًا.',
            'trap': '❌ إنَّ الدرسُ مفيدٌ -> ✅ "إنَّ" birinchi so‘zni Mansub (الدرسَ) qiladi!',
            'practice_prompt': 'Inna va Kana opa-singillari qoidasini qisqa taqqoslash formulasida tushuntiring.',
        },
    ],
    'tr': [
        {
            'title': 'Büyük ve Küçük Ünlü Uyumu (Unlilar Uyg‘unligi)',
            'formula': 'Kalın (a, ı, o, u) -> -lar/-da/-a | İnce (e, i, ö, ü) -> -ler/-de/-e',
            'example': 'kitap-lar-da (kitoblarda) | ev-ler-de (uylarda) | göz-lük-çü (ko‘zoynakchi).',
            'trap': '❌ evde değil "evda" emas! İnce unli (e) -> -de qo‘shimchasini oladi.',
            'practice_prompt': 'Turk tilida unlilar uyg‘unligi va ünsüz yumuşaması qoidalarini mashq qildiring.',
        },
        {
            'title': 'Sıfat-Fiil (-dığı / -ecek) Ergash Gaplari',
            'formula': '[Ega (-in)] + [Fe’l + -dık/-ecek + Egalik] + [Kelishik]',
            'example': 'Senin söylediğin sözü çok beğendim (Sen aytgan so‘z menga juda yoqdi).',
            'trap': '❌ Sen söylediğin söz -> ✅ Ko‘pincha egalik kelishigi + egalik qo‘shimchasi (-in ... -in) mos keladi.',
            'practice_prompt': 'Turk tilida "-dığı" va "-eceği" qo‘shimchalari bilan murakkab gap tuzishni o‘rgating.',
        },
    ],
    'de': [
        {
            'title': 'Verbposition: Hauptsatz (V2) vs Nebensatz (Verb-Ende)',
            'formula': 'Hauptsatz: [Pos.1 + V2 (tusalgan) + ... ] | Nebensatz: [weil/dass/obwohl + S + ... + V_Ende]',
            'example': 'Ich lerne Deutsch, weil ich in Berlin studieren möchte.',
            'trap': '❌ ...weil ich möchte in Berlin studieren. -> ✅ ...weil ich in Berlin studieren möchte.',
            'practice_prompt': 'Nemis tilida V2 va Nebensatz (weil, dass, obwohl, wenn) so‘z tartibini mashq qildiring.',
        },
        {
            'title': '4 Kasus: Nominativ · Genitiv · Dativ · Akkusativ',
            'formula': 'Dativ-Präp: aus, bei, mit, nach, seit, von, zu | Akkusativ: für, ohne, gegen, um, durch',
            'example': 'Ich fahre mit dem Zug (Dativ) in die Stadt (Akkusativ).',
            'trap': '❌ mit den Zug -> ✅ "mit" doim Dativ talab qiladi: mit dem Zug!',
            'practice_prompt': 'Nemis tilida Dativ va Akkusativ predloglari bo‘yicha 5 ta misol va sinov bering.',
        },
    ],
    'ko': [
        {
            'title': '은/는 (Mavzu) vs 이/가 (Subyekt/Yangi ma’lumot)',
            'formula': '[Undosh + 은 / Unli + 는] (taqqoslash, mavzu) | [Undosh + 이 / Unli + 가] (aniq ega)',
            'example': '저는 학생입니다 (Men esa talabaman) | 누가 왔어요? 민수가 왔어요 (Kim keldi? Minsu keldi).',
            'trap': '❌ 누구는 왔어요? -> ✅ "Kim?" (누구) so‘rog‘iga doim 이/가 (누가) qo‘shiladi.',
            'practice_prompt': 'Koreys tilida 은/는 va 이/가 hamda 에 vs 에서 farqini 5 ta hayotiy misolda o‘rgating.',
        },
        {
            'title': 'Sabab va Ziddiyat Bog‘lovchilari (-아/어서 vs -지만)',
            'formula': 'Fe’l/Sifat negizi + [-아/어서 (sabab, buyruq bilan ishlamaydi!)] / [-(으)니까] / [-지만 (lekin)]',
            'example': '비가 와서 집에 있어요 (Yomg‘ir yog‘ayotgani uchun uydaman).',
            'trap': '❌ 시간이 없어서 빨리 가세요! -> ✅ Buyruq (-세요) bilan -(으)니까 ishlatiladi: 시간이 없으니까!',
            'practice_prompt': 'Koreys tilida -아/어서, -(으)니까 va -기 때문에 farqini formula bilan tushuntiring.',
        },
    ],
    'fr': [
        {
            'title': 'Passé composé vs Imparfait',
            'formula': 'Passé composé: [avoir/être + V3] (aniq voqea) | Imparfait: [-ais/-ais/-ait] (fon, odat)',
            'example': 'Il pleuvait (Imparfait — fon) quand je suis sorti (Passé composé — aniq harakat).',
            'trap': '❌ Quand je suis entré, il a dormi -> ✅ Il dormait (fon davom etayotgan edi).',
            'practice_prompt': 'Fransuz tilida Passé composé va Imparfait o‘rtasidagi farqni 5 ta misol bilan mashq qildiring.',
        },
        {
            'title': 'Le Subjonctif (Istak, Zarurat va His-tuyg‘u)',
            'formula': '[Il faut que / Bien que / Je veux que] + S + Verbe au Subjonctif (-e, -es, -e, -ions, -iez, -ent)',
            'example': 'Bien qu’il soit tard, nous continuons à travailler.',
            'trap': '❌ Il faut que tu viens -> ✅ Il faut que tu viennes!',
            'practice_prompt': 'Fransuz Subjonctif triggers va eng muhim noto‘g‘ri fe’llarni jadvalda bering.',
        },
    ],
    'es': [
        {
            'title': 'Ser vs Estar (Oltin Formula)',
            'formula': 'SER (DOCTOR: ta’rif, kasb, vaqt, kelib chiqish) vs ESTAR (PLACE: joy, holat, kayfiyat)',
            'example': 'Ella es inteligente (doimiy xususiyat), pero hoy está cansada (hozirgi holat).',
            'trap': '❌ Madrid es en España -> ✅ Joylashuv uchun doim ESTAR: Madrid está en España!',
            'practice_prompt': 'Ispan tilida Ser va Estar bilan ma’nosi o‘zgaradigan sifatlar (listo, aburrido, rico) ni mashq qildir.',
        },
        {
            'title': 'Subjuntivo (WEIRDO Qoidasi)',
            'formula': '[Espero que / Dudo que / Es imprescindible que] + S + Subjuntivo (-ar->-e, -er/-ir->-a)',
            'example': 'Es imprescindible que domines el vocabulario académico.',
            'trap': '❌ Espero que tienes éxito -> ✅ Espero que tengas éxito!',
            'practice_prompt': 'Ispan Subjuntivo WEIRDO formulasini misollar bilan tushuntirib mashq qildiring.',
        },
    ],
    'zh': [
        {
            'title': '把字句 (Bǎ strukturasi — Natija va Ta’sir)',
            'formula': '[Ega] + 把 + [Aniq Obyekt] + [Fe’l + Natija/Yo‘nalish/了]',
            'example': '我把作业做完了 (Wǒ bǎ zuòyè zuòwán le — Vazifamni bajarib tugatdim).',
            'trap': '❌ 我把书看 (tugallanmagan fe’l yolg‘iz kelmaydi!) -> ✅ 我把书看完了 (o‘qib tugatdim).',
            'practice_prompt': 'Xitoy tilida 把 (bǎ) va 被 (bèi) gap qoliplarini Pinyin va ohanglari bilan o‘rgating.',
        },
        {
            'title': 'Aspect Particles: 了 (le) · 过 (guò) · 着 (zhe)',
            'formula': '了 (yakun / o‘zgarish) | 过 (hayotiy tajriba "...ganman") | 着 (davomiy holat)',
            'example': '我去过北京 (Wǒ qù guo Běijīng — Pekinda bo‘lganman).',
            'trap': '❌ 昨天我去了了 -> ✅ Tugallangan aniq harakat uchun fe’ldan keyin bitta 了 yetarli.',
            'practice_prompt': '了, 过 va 着 yuklamalarining farqini HSK 4–5 misollari bilan tushuntiring.',
        },
    ],
    'ja': [
        {
            'title': 'Yapon Partikllari: は vs が · に vs で',
            'formula': 'は (mavzu "haqida") | が (yangi subyekt / "kim/nima?") | で (harakat joyi) | に (bo‘lish joyi / maqsad)',
            'example': '図書館[としょかん]で本[ほん]を読[よ]みます (Kutubxonada kitob o‘qiyman).',
            'trap': '❌ 図書館に勉強します -> ✅ Harakat sodir bo‘layotgan joy uchun で: 図書館で勉強します!',
            'practice_prompt': 'Yapon tilida は vs が va に vs で partikllarini 5 ta JLPT misoli bilan mashq qildiring.',
        },
        {
            'title': 'て-forma va N2 Sabab/Ziddiyat Qoliplari',
            'formula': '[V-て + います (davomiy)] / [V-て + みます (sinab ko‘rmoq)] / [N + にもかかわらず (...ga qaramasdan)]',
            'example': '困難[こんなん]にもかかわらず、挑戦[ちょうせん]し続[つづ]けました。',
            'trap': '❌ 雨だにもかかわらず -> ✅ Ot / Na-sifatga to‘g‘ridan-to‘g‘ri ulanadi: 雨にもかかわらず!',
            'practice_prompt': 'て-forma va JLPT N3/N2 bog‘lovchi qoliplarini Furigana bilan o‘rgating.',
        },
    ],
    'it': [
        {
            'title': 'Passato prossimo: Essere vs Avere',
            'formula': 'Harakat va holat o‘zgarishi (andare, venire, nascere) -> ESSERE (+ jins/son moslashuvi!) | Boshqalar -> AVERE',
            'example': 'Maria è partita ieri (a tugaydi!) | Marco ha studiato italiano.',
            'trap': '❌ Maria è partito ieri -> ✅ Essere bilan sifatdosh jinsga moslashadi: Maria è partita!',
            'practice_prompt': 'Italyan tilida Essere va Avere yordamchi fe’llari hamda moslashuv qoidasini mashq qildiring.',
        },
        {
            'title': 'Il Congiuntivo (Penso che / Sebbene)',
            'formula': '[Penso che / Credo che / Sebbene / Affinché] + S + Congiuntivo',
            'example': 'Sebbene sia difficile, continuo a migliorare ogni giorno.',
            'trap': '❌ Penso che lui è bravo -> ✅ Penso che lui sia bravo!',
            'practice_prompt': 'Italyan tilida Congiuntivo presente qoidalarini 5 ta CILS misoli bilan o‘rgating.',
        },
    ],
    'uz': [
        {
            'title': 'O‘zbek Tilining 3 Yirik Lahjasi va Hozirgi Zamon Qo‘shimchalari',
            'formula': 'Adabiy [-yapman/-moqda] | Toshkent [-vomman/-votti] | Samarqand-Buxoro [-omman/-opti] | Xorazm [-yabman/-yabdi]',
            'example': 'Adabiy: U kelyapti -> Toshkent: U kevotti -> Samarqand: U kelopti -> Xorazm: U galyabdi.',
            'trap': '❌ Rasmiy inshoda sheva qo‘shimchalarini aralashtirish -> ✅ Rasmiy yozuvda adabiy me’yor, jonli suhbatda tabiiy sheva!',
            'practice_prompt': 'O‘zbek tilining Qarluq, Qipchoq va O‘g‘uz lahjalari hamda hududiy shevalarining talaffuz farqlarini jadval va jonli dialoglar bilan o‘rgating.',
        },
        {
            'title': 'Orfoepiya va Notiqlik: Q vs G‘, X vs H va Urg‘u Me’yori',
            'formula': 'Chuqur til orqa [q / g‘ / x] vs Bo‘g‘iz [h] | Urg‘u odatda oxirgi bo‘g‘inga tushadi (istisno: hózir, álbaytta, hámma)',
            'example': 'Xol (yuzdagi xol) vs Hol (ahvol); Shox (daraxt shoxi) vs Shoh (podshoh).',
            'trap': '❌ «Hozirgina keldim»da x/h va urg‘uni adashtirish -> ✅ Ma’no farqlovchi paronim tovushlarni aniq talaffuz qilish!',
            'practice_prompt': 'O‘zbek adabiy talaffuzi (orfoepiya), X va H farqi hamda notiqlik ohangini (mayin, salobatli, tez va sekin) mashq qildiring.',
        },
    ],
    'default': [
        {
            'title': 'Universal 5-Qadamli Professor Grammatika Formulasi',
            'formula': '1 Jumla Mohiyat -> [+ / - / ?] Formula -> 3 Darajali Misol -> ❌/✅ Tuzoq -> Mini-Mashq',
            'example': 'Har qanday yangi mavzuni avval formula qolipiga soling, so‘ng 3 ta shaxsiy gap tuzing.',
            'trap': '❌ Qoidani yodlab gap tuzmaslik -> ✅ Darhol jonli nutqda 1 marta qo‘llash.',
            'practice_prompt': 'Hozirgi tilim bo‘yicha eng asosiy 5 ta gap tuzish formulasini jadval qilib bering.',
        },
    ],
}


PROFESSOR_QUIZ_BANK: dict[str, list[dict]] = {
    'en': [
        {
            'question': '[Grammar Formula] Choose the C1 Inverted Conditional equivalent of: "If you had informed me earlier, I would have helped."',
            'options': [
                'Had you informed me earlier, I would have helped.',
                'Did you inform me earlier, I would have helped.',
                'Were you to inform me earlier, I would have helped.',
                'Have you informed me earlier, I would help.',
            ],
            'answer': 'Had you informed me earlier, I would have helped.',
            'note': 'Professor Formula: Type 3 Inversion -> [Had + Subject + V3, Subject + would have + V3].',
        },
        {
            'question': '[Vocabulary Collocation] Which verb naturally collocates with "a problem / risk" at IELTS Band 8.0+ level to mean "reduce severity"?',
            'options': [
                'mitigate',
                'manufacture',
                'exaggerate',
                'procrastinate',
            ],
            'answer': 'mitigate',
            'note': 'Collocation: "mitigate a risk / mitigate the negative impact" (xavf yoki salbiy ta’sirni yumshatmoq).',
        },
        {
            'question': '[Writing Coherence] Which linker introduces a contrasting concession before a strong main clause?',
            'options': [
                'Notwithstanding the initial challenges, the project succeeded.',
                'Consequently the initial challenges, the project succeeded.',
                'Furthermore the initial challenges, the project succeeded.',
                'Because of the initial challenges, the project succeeded.',
            ],
            'answer': 'Notwithstanding the initial challenges, the project succeeded.',
            'note': '"Notwithstanding + Noun Phrase" = "...ga qaramasdan" (C1/C2 Academic Writing).',
        },
        {
            'question': '[Speaking Idiom] In natural fluent English, what does "hit the nail on the head" mean?',
            'options': [
                'To describe the exact core truth of a situation',
                'To make a careless grammatical mistake',
                'To work physically hard all day',
                'To postpone an important decision',
            ],
            'answer': 'To describe the exact core truth of a situation',
            'note': 'Nishonga aniq urmoq — muammoning eng aniq nuqtasini topib aytmoq.',
        },
        {
            'question': '[Error X-Ray] Find the 100% grammatically correct sentence:',
            'options': [
                'Scarcely had the lecture begun when the lights went out.',
                'Scarcely the lecture had begun than the lights went out.',
                'Scarcely had the lecture began when the lights went out.',
                'Scarcely did the lecture begun when the lights went out.',
            ],
            'answer': 'Scarcely had the lecture begun when the lights went out.',
            'note': 'Formula: [Scarcely/Hardly + had + S + V3 + when + S + V2].',
        },
    ],
    'ru': [
        {
            'question': "[Grammatika Formulasi] «Несмотря на то, что» iborasining qisqa C1 muqobili qaysi?",
            'options': ['Несмотря на + существительное', 'Хотя + глагол', 'Потому что', 'Всё же + глагол'],
            'answer': 'Несмотря на + существительное',
            'note': "Formula: «Несмотря на усталость, он продолжал» = «Charchoqqa qaramasdan, u davom etdi» (C1 qisqartma).",
        },
        {
            'question': "[Kollokatsiya] «способствовать» fe'li bilan eng tabiiy birikma va kelishik qaysi?",
            'options': ['способствовать развитию (Дат.)', 'способствовать стол (Им.)', 'способствовать быстро (Наречие)', 'способствовать книгу (Вин.)'],
            'answer': 'способствовать развитию (Дат.)',
            'note': "«Способствовать + Дательный падеж» -> rivojlanishga ko'maklashmoq.",
        },
        {
            'question': "[Writing Coherence] «Благодаря» predlogidan keyin qaysi kelishik ishlatiladi?",
            'options': ['Дательный падеж (кому? чему?)', 'Родительный падеж (кого? чего?)', 'Винительный падеж (кого? что?)', 'Именительный падеж'],
            'answer': 'Дательный падеж (кому? чему?)',
            'note': "To‘g‘ri: Благодаря упорному труду (Дат.), emas «благодаря труда»!",
        },
        {
            'question': "[Speaking Idiom] «Воплощать в жизнь» iborasining aniq ma’nosi nima?",
            'options': ["G‘oyani amalda ro‘yobga chiqarmoq", "Vaqtinchalik orqaga surmoq", "Xatoni yashirmoq", "Shunchaki orzu qilmoq"],
            'answer': "G‘oyani amalda ro‘yobga chiqarmoq",
            'note': "Воплощать + Вин. + в жизнь = orzu yoki rejani hayotga tatbiq etmoq.",
        },
        {
            'question': "[Error X-Ray] Qaysi gapda НСВ / СВ (fe’l turi) 100% to‘g‘ri ishlatilgan?",
            'options': [
                'Вчера я долго решал задачу и наконец решил её.',
                'Вчера я долго решил задачу и наконец решал её.',
                'Он всегда прочёл эту книгу каждый вечер.',
                'Завтра я долго напишу это письмо два часа.',
            ],
            'answer': 'Вчера я долго решал задачу и наконец решил её.',
            'note': "«Долго» (jarayon) -> НСВ (решал); «наконец» (natija) -> СВ (решил).",
        },
    ],
    'ar': [
        {
            'question': "[Grammatika Formulasi] «إنَّ» yuklamasidan keyin keluvchi Ism qaysi holatda (I‘rab) bo‘ladi?",
            'options': ['Mansub (فَتحة -a)', 'Marfu‘ (ضَمّة -u)', 'Majrur (كَسرة -i)', 'Majzum (سُكون)'],
            'answer': 'Mansub (فَتحة -a)',
            'note': 'Formula: إنَّ + [Ism Mansub (-a)] + [Xabar Marfu‘ (-u)]. Masalan: إنَّ العِلْمَ نُورٌ.',
        },
        {
            'question': "[Vocabulary Collocation] «بَرْقَرور rivojlanish» ma’nosini beruvchi rasmiy arabcha kollokatsiya qaysi?",
            'options': ['تَنْمِيَة مُسْتَدَامَة', 'فَرْق صَغِير', 'مَاء بَارِد', 'يَوْم جَدِيد'],
            'answer': 'تَنْمِيَة مُسْتَدَامَة',
            'note': 'Tanmiya Mustadama (تنمية مستدامة) — xalqaro akademik va iqtisodiy atama.',
        },
        {
            'question': "[Writing Coherence] «Shunga qaramasdan» ma’nosini beruvchi rasmiy bog‘lovchi qaysi?",
            'options': ['عَلَى الرَّغْمِ مِنْ ذَلِكَ', 'بِسَبَبِ ذَلِكَ', 'أَوَّلاً وَقَبْلَ كُلِّ شَيْء', 'فِي الحَقِيقَةِ فَقَطْ'],
            'answer': 'عَلَى الرَّغْمِ مِنْ ذَلِكَ',
            'note': '«عَلَى الرَّغْمِ مِنْ (+ Majrur)» = "...ga qaramasdan / shunga qaramasdan".',
        },
        {
            'question': "[Speaking Idiom] «دَوْر مِحْوَرِيّ» iborasining ma’nosi nima?",
            'options': ['Hal qiluvchi, markaziy rol', 'Kichik va sezilmas vazifa', 'Tashqi ko‘rinish', 'Tasodifiy uchrashuv'],
            'answer': 'Hal qiluvchi, markaziy rol',
            'note': 'Mihwari (محوري) = o‘zak/mehvar bo‘lgan, hal qiluvchi.',
        },
        {
            'question': "[Error X-Ray] Qaysi Izofa (الإضافة) birikmasi 100% to‘g‘ri yozilgan?",
            'options': ['كِتَابُ الطَّالِبِ', 'الكِتَابُ الطَّالِبِ', 'كِتَابٌ الطَّالِبُ', 'كِتَابُ الطَّالِبَ'],
            'answer': 'كِتَابُ الطَّالِبِ',
            'note': 'Izofa qoidasi: Mudofda (كِتَابُ) AL va tanvin bo‘lmaydi, Mudof ilayhi (الطَّالِبِ) esa Majrur (-i) bo‘ladi.',
        },
    ],
    'tr': [
        {
            'question': "[Grammatika Formulasi] «Gidiyorum» so‘zida «git-» ildizidagi t -> d o‘zgarishi qaysi qoidaga kiradi?",
            'options': ['Ünsüz yumuşaması (Undosh yumshashi)', 'Büyük ünlü uyumu', 'Ünlü düşmesi', 'Kaynak harfi'],
            'answer': 'Ünsüz yumuşaması (Undosh yumshashi)',
            'note': 'p/ç/t/k bilan tugagan so‘z unli bilan boshlanuvchi qo‘shimcha olsa, b/c/d/ğ ga yumshaydi (git+iyor -> gidiyor).',
        },
        {
            'question': "[Vocabulary Collocation] «Kapsamlı bir araştırma» birikmasining aniq tarjimasi nima?",
            'options': ['Keng qamrovli tadqiqot', 'Qisqa muddatli sayohat', 'Yuzaki fikr', 'Oddiy topshiriq'],
            'answer': 'Keng qamrovli tadqiqot',
            'note': 'Kapsamlı (keng qamrovli) + araştırma (tadqiqot) — TÖMER C1 kollokatsiyasi.',
        },
        {
            'question': "[Writing Coherence] Rasmiy matnda «Biroq / Shunga qaramay» ma’nosini beruvchi C1 bog‘lovchi qaysi?",
            'options': ['Buna rağmen / Ancak', 'Bu yüzden', 'İlk olarak', 'Özetle'],
            'answer': 'Buna rağmen / Ancak',
            'note': '«-e rağmen» (dativ + rağmen) = "...ga qaramasdan".',
        },
        {
            'question': "[Speaking Idiom] «Vazgeçilmez» sifati qaysi ma’noda ishlatiladi?",
            'options': ['Voz kechib bo‘lmaydigan, o‘ta zarur', 'Tez unutiladigan', 'Foydasiz va ortiqcha', 'Oson almashtiriladigan'],
            'answer': 'Voz kechib bo‘lmaydigan, o‘ta zarur',
            'note': '«Zamanımızda yabancı dil öğrenmek vazgeçilmezdir.»',
        },
        {
            'question': "[Error X-Ray] Unlilar uyg‘unligi (Ünlü uyumu) bo‘yicha 100% to‘g‘ri variant qaysi?",
            'options': [
                'Öğrenciler kütüphanede ders çalışıyorlar.',
                'Öğrencilar kütüphanada ders çalışıyorlar.',
                'Öğrenciler kütüphaneda ders çalışıyorler.',
                'Öğrencilar kütüphanede ders çalışıyörlar.',
            ],
            'answer': 'Öğrenciler kütüphanede ders çalışıyorlar.',
            'note': 'İnce unlilar (öğrenci, kütüphane) -> -ler/-de oladi; çalış-iyor esa kalın -yor/-lar bilan uyg‘unlashadi.',
        },
    ],
    'de': [
        {
            'question': "[Grammatika Formulasi] «Ich bleibe zu Hause, _____ es stark regnet.» (Sabab bog‘lovchisi) — to‘g‘ri davomi qaysi?",
            'options': ['weil es stark regnet', 'weil regnet es stark', 'weil stark regnet es', 'denn es regnet stark nicht'],
            'answer': 'weil es stark regnet',
            'note': 'Formula: Nebensatz mit «weil / dass / obwohl» -> tusalgan fe’l (regnet) gapning ENG OXIRIDA keladi.',
        },
        {
            'question': "[Vocabulary Collocation] Nemis tilida «Sicherheit gewährleisten» nimani anglatadi?",
            'options': ['Xavfsizlikni kafolatlamoq / ta’minlamoq', 'Xavfni oshirmoq', 'Shartnomani bekor qilmoq', 'Vaqtni boy bermoq'],
            'answer': 'Xavfsizlikni kafolatlamoq / ta’minlamoq',
            'note': 'Gewährleisten — B2/C1 rasmiy va biznes uslubidagi kuchli fe’l.',
        },
        {
            'question': "[Writing Coherence] C1 inshoda «Shunga qaramasdan» ma’nosini beruvchi inversiya bog‘lovchisi qaysi?",
            'options': ['Dennoch (+ Verb an Position 2)', 'Deshalb (+ Verb an Position 2)', 'Darüber hinaus', 'Zunächst einmal'],
            'answer': 'Dennoch (+ Verb an Position 2)',
            'note': '«Es ist schwer; dennoch lohnt es sich.» (Dennoch 1-o‘rinda, fe’l 2-o‘rinda!).',
        },
        {
            'question': "[Speaking Idiom] «Der ausschlaggebende Faktor» iborasi nimani bildiradi?",
            'options': ['Hal qiluvchi omil', 'Ikkinchi darajali detal', 'Tasodifiy xato', 'Boshlang‘ich taxmin'],
            'answer': 'Hal qiluvchi omil',
            'note': 'Ausschlaggebend = tarozi pallasini bosuvchi, hal qiluvchi.',
        },
        {
            'question': "[Error X-Ray] Predlog va kelishik (Kasus) jihatidan 100% to‘g‘ri gap qaysi?",
            'options': [
                'Ich fahre jeden Morgen mit dem Bus zur Arbeit.',
                'Ich fahre jeden Morgen mit den Bus zur Arbeit.',
                'Ich fahre jeden Morgen mit der Bus zu Arbeit.',
                'Ich fahre jeden Morgen für dem Bus zur Arbeit.',
            ],
            'answer': 'Ich fahre jeden Morgen mit dem Bus zur Arbeit.',
            'note': '«mit» doim Dativ talab qiladi: der Bus -> mit dem Bus; die Arbeit -> zu + der = zur Arbeit.',
        },
    ],
    'ko': [
        {
            'question': "[Grammatika Formulasi] Buyruq (-세요) yoki taklif (-읍시다) bilan qaysi sabab qo‘shimchasi ishlatiladi?",
            'options': ['-(으)니까', '-아/어서', '-지만', '-거나'],
            'answer': '-(으)니까',
            'note': 'Qoida: -아/어서 buyruq/taklif bilan ishlamaydi! «시간이 없으니까 빨리 가세요.»',
        },
        {
            'question': "[Vocabulary Collocation] «위기를 극복하다» birikmasining ma’nosi nima?",
            'options': ['Inqirozni / qiyinchilikni yengib o‘tmoq', 'Yangi muammo yaratmoq', 'Vaziyatdan qochmoq', 'Ishni keyinga qoldirmoq'],
            'answer': 'Inqirozni / qiyinchilikni yengib o‘tmoq',
            'note': '위기 (inqiroz) + 극복하다 (yengib o‘tmoq) — TOPIK II eng faol kollokatsiyasi.',
        },
        {
            'question': "[Writing Coherence] Akademik inshoda «Nafaqat A, balki B ham» konstruksiyasi qaysi?",
            'options': ['-(으)ㄹ 뿐만 아니라', '-기 때문에', '-(으)므로', '-는 반면에'],
            'answer': '-(으)ㄹ 뿐만 아니라',
            'note': '«지식뿐만 아니라 경험도 중요하다» = Nafaqat bilim, balki tajriba ham muhim.',
        },
        {
            'question': "[Speaking Idiom] «필수적인 요소» iborasi nimani bildiradi?",
            'options': ['Eng zarur / ajralmas unsur', 'Keraksiz qo‘shimcha', 'Tasodifiy natija', 'Oddiy misol'],
            'answer': 'Eng zarur / ajralmas unsur',
            'note': '필수적이다 (zaruriy) + 요소 (unsur/omil).',
        },
        {
            'question': "[Error X-Ray] Harakat sodir bo‘layotgan joy partikli (에 vs 에서) to‘g‘ri ishlatilgan gap qaysi?",
            'options': [
                '도서관에서 한국어를 공부해요.',
                '도서관에 한국어를 공부해요.',
                '집에서 가요.',
                '학교에서 있어요.',
            ],
            'answer': '도서관에서 한국어를 공부해요.',
            'note': 'Faol harakat joyi (o‘qish, ishlash) -> 에서; joylashuv/borish yo‘nalishi -> 에.',
        },
    ],
    'fr': [
        {
            'question': "[Grammaire C1] Qaysi gapda «Subjonctif» to'g'ri ishlatilgan?",
            'options': [
                'Il faut que tu viennes maintenant.',
                'Il faut que tu viens maintenant.',
                'Je sais que tu viennes.',
                'Il pense que tu puisses.',
            ],
            'answer': 'Il faut que tu viennes maintenant.',
            'note': '«Il faut que» -> Subjonctif talab qiladi: venir -> vienne/viennes.',
        },
        {
            'question': "[Vocabulaire B2] «Néanmoins» so'zi qaysi ma'noni bildiradi?",
            'options': ['Shunga qaramasdan, baribir', 'Shuning uchun', 'Demak, xulosa qilib', 'Avvalo, birinchi navbatda'],
            'answer': 'Shunga qaramasdan, baribir',
            'note': "«Néanmoins» = nevertheless -> ziddiyatni ifodalovchi C1 bog'lovchi.",
        },
        {
            'question': "[Writing Coherence] «Bien que» (Garchi ... bo‘lsa ham) bog‘lovchisidan keyin qaysi mayl ishlatiladi?",
            'options': ['Le Subjonctif', 'Le Futur simple', 'L’Impératif', 'Le Conditionnel passé'],
            'answer': 'Le Subjonctif',
            'note': '«Bien que ce soit difficile, nous réussirons.» — DELF B2/C1 oltin qoidasi.',
        },
        {
            'question': "[Speaking Idiom] «Un outil incontournable» iborasining ma’nosi nima?",
            'options': ['Chetlashib bo‘lmaydigan, o‘ta zarur vosita', 'Eskirgan asbob', 'Taqiqlangan narsa', 'Foydasiz buyum'],
            'answer': 'Chetlashib bo‘lmaydigan, o‘ta zarur vosita',
            'note': 'Incontournable — zamonaviy fransuz matbuotida eng ko‘p uchraydigan C1 sifat.',
        },
        {
            'question': "[Error X-Ray] Passé composé bilan «être» yordamchi fe’li moslashuvi to‘g‘ri berilgan gap qaysi?",
            'options': [
                'Marie est partie tôt ce matin.',
                'Marie est parti tôt ce matin.',
                'Marie a partie tôt ce matin.',
                'Marie est partis tôt ce matin.',
            ],
            'answer': 'Marie est partie tôt ce matin.',
            'note': '«être» bilan kelgan sifatdosh ega (Marie — jenskiy rod) bilan jins va sonda moslashadi (-e).',
        },
    ],
    'es': [
        {
            'question': "[Gramática C1] «Si hubiera estudiado más, habría aprobado» — bu qaysi conditional?",
            'options': ['Condicional Perfecto (Type 3)', 'Condicional Simple (Type 2)', 'Presente de Subjuntivo', 'Futuro Perfecto'],
            'answer': 'Condicional Perfecto (Type 3)',
            'note': "Formula: Si + hubiera/hubiese + V3 -> habría + V3 (o'tmishdagi imkonsiz shart).",
        },
        {
            'question': "[Vocabulary Collocation] «Un argumento contundente» nimani bildiradi?",
            'options': ['Kuchli, ishonchli va hal qiluvchi dalil', 'Shubhali gumon', 'Qisqa savol', 'Noto‘g‘ri xulosa'],
            'answer': 'Kuchli, ishonchli va hal qiluvchi dalil',
            'note': 'Contundente — DELE B2/C1 munozaralarida eng yuqori baholanadigan kollokatsiya.',
        },
        {
            'question': "[Writing Coherence] «Por consiguiente» bog‘lovchisining aniq vazifasi nima?",
            'options': ['Natija va xulosa bildirish (shuning uchun)', 'Ziddiyat bildirish', 'Misol keltirish', 'Vaqt tartibini ko‘rsatish'],
            'answer': 'Natija va xulosa bildirish (shuning uchun)',
            'note': '«Por consiguiente / En consecuencia» = C1 akademik natija bog‘lovchisi.',
        },
        {
            'question': "[Speaking Idiom] «Es imprescindible + infinitivo» iborasining ma’nosi nima?",
            'options': ['Mutlaqo zarur / shart', 'Mutlaqo taqiqlangan', 'Ehtimoldan yiroq', 'Shunchaki qo‘shimcha'],
            'answer': 'Mutlaqo zarur / shart',
            'note': '«Es imprescindible practicar todos los días.»',
        },
        {
            'question': "[Error X-Ray] Ser vs Estar qoidasi bo‘yicha 100% to‘g‘ri gap qaysi?",
            'options': [
                'El museo está en el centro de la ciudad.',
                'El museo es en el centro de la ciudad.',
                'Hoy yo soy muy cansado.',
                'Madrid es en España.',
            ],
            'answer': 'El museo está en el centro de la ciudad.',
            'note': 'Joylashuv (qayerda?) uchun doim ESTAR, hozirgi charchoq holati uchun ham ESTAR (estoy cansado).',
        },
    ],
    'zh': [
        {
            'question': "[语法 HSK5] «虽然…但是…» konstruksiyasining ingliz tilidagi muqobili qaysi?",
            'options': ['Although… nevertheless…', 'Because… therefore…', 'If… then…', 'Not only… but also…'],
            'answer': 'Although… nevertheless…',
            'note': "虽然 (garchi) + 但是 (lekin/ammo) -> ziddiyat bog'lovchisi. «虽然很难，但是值得。»",
        },
        {
            'question': "[Vocabulary HSK5] «坚持不懈 (jiānchí bùxiè)» iborasining ma’nosi nima?",
            'options': ['Qat’iyat va sabr bilan to‘xtovsiz harakat qilmoq', 'Bir kunda voz kechmoq', 'Tasodifan yutib olmoq', 'Shoshilib xato qilmoq'],
            'answer': 'Qat’iyat va sabr bilan to‘xtovsiz harakat qilmoq',
            'note': '坚持不懈地努力 = uzluksiz matonat bilan harakat qilish.',
        },
        {
            'question': "[Writing Coherence] Rasmiy matnda «Nafaqat..., balki...» qolipi qaysi?",
            'options': ['不仅…而且… (bùjǐn… érqiě…)', '如果…就…', '只有…才…', '一边…一边…'],
            'answer': '不仅…而且… (bùjǐn… érqiě…)',
            'note': '不仅 (nafaqat) + 而且 (balki / yana) — HSK 4–6 yozuvining asosiy qolipi.',
        },
        {
            'question': "[Speaking Idiom] «相辅相成 (xiāng fǔ xiāng chéng)» chengyu iborasi nimani bildiradi?",
            'options': ['Ikki narsa bir-birini to‘ldirib kuchaytirishi', 'Bir-biriga qarshi chiqishi', 'Alohida-alohida yo‘qolishi', 'Hech qanday aloqasi yo‘qligi'],
            'answer': 'Ikki narsa bir-birini to‘ldirib kuchaytirishi',
            'note': 'Masalan: 理论和实践相辅相成 (Nazariya va amaliyot bir-birini to‘ldiradi).',
        },
        {
            'question': "[Error X-Ray] 把 (bǎ) konstruksiyasi grammatik jihatdan 100% to‘g‘ri tuzilgan gap qaysi?",
            'options': [
                '我把作业做完了。',
                '我把作业做。',
                '我做了把作业。',
                '我把作业不知道。',
            ],
            'answer': '我把作业做完了。',
            'note': 'Formula: S + 把 + O + Fe’l + Natija/了 (做完 — bajarib tugatmoq). Yolg‘iz fe’l bilan tugamaydi!',
        },
    ],
    'ja': [
        {
            'question': "[文法 JLPT N2] «〜にもかかわらず» iborasining ma'nosi nima?",
            'options': ['...ga qaramasdan (despite)', '...sababli (because)', '...uchun (in order to)', '...kabi (as if)'],
            'answer': '...ga qaramasdan (despite)',
            'note': "「雨にもかかわらず出かけた」= Yomg'irga qaramasdan chiqib ketdi. C1/N2 darajasi.",
        },
        {
            'question': "[Vocabulary Collocation] «困難を克服する (konnan wo kokufuku suru)» nimani bildiradi?",
            'options': ['Qiyinchilikni yengib o‘tmoq', 'Qiyinchilikdan qochmoq', 'Ishni to‘xtatmoq', 'Shunchaki kuzatmoq'],
            'answer': 'Qiyinchilikni yengib o‘tmoq',
            'note': '克服 (kokufuku) = yengish; JLPT N2 akademik lug‘at.',
        },
        {
            'question': "[Writing Coherence] Yapon matnida «Bir tomondan..., boshqa tomondan...» (qarama-qarshi jihat) qolipi qaysi?",
            'options': ['一方で (ippō de)', 'なぜなら (nazenara)', 'たとえば (tatoeba)', 'つまり (tsumari)'],
            'answer': '一方で (ippō de)',
            'note': 'A のメリットがある一方で、B という課題もある (Bir tomondan foydasi bor, ikkinchi tomondan muammo ham bor).',
        },
        {
            'question': "[Speaking Idiom] «臨機応変 (rinki ōhen)» iborasi qaysi xislatni anglatadi?",
            'options': ['Vaziyatga qarab tez va oqilona moslashish', 'Qoidalarga ko‘r-ko‘rona ergashish', 'Hech qachon qaror qilmaslik', 'Faqat o‘tmishni eslash'],
            'answer': 'Vaziyatga qarab tez va oqilona moslashish',
            'note': '臨機応変に対応する = vaziyatga mos tarzda harakat qilish (JLPT N1).',
        },
        {
            'question': "[Error X-Ray] Harakat joyi partikli (で vs に) 100% to‘g‘ri qo‘yilgan gap qaysi?",
            'options': [
                '図書館で日本語を勉強します。',
                '図書館に日本語を勉強します。',
                '図書館が日本語を勉強します。',
                '東京へ住んでいます。',
            ],
            'answer': '図書館で日本語を勉強します。',
            'note': 'Harakat sodir bo‘ladigan joy (勉強します — o‘qiyman) bilan で ishlatiladi!',
        },
    ],
    'it': [
        {
            'question': "[Grammatica C1] «Sebbene / Benché» bog‘lovchilaridan keyin qaysi fe’l mayli ishlatiladi?",
            'options': ['Il Congiuntivo', 'L’Indicativo futuro', 'L’Imperativo', 'Il Gerundio'],
            'answer': 'Il Congiuntivo',
            'note': '«Sebbene sia tardi, studio ancora.» — CILS B2/C1 oltin qoidasi.',
        },
        {
            'question': "[Vocabulary Collocation] «Un’esecuzione impeccabile» iborasining ma’nosi nima?",
            'options': ['Beg‘ubor va nuqsonsiz ijro', 'Shoshilinch va xato ish', 'Oddiy mashq', 'Kechikkan natija'],
            'answer': 'Beg‘ubor va nuqsonsiz ijro',
            'note': 'Impeccabile — hech qanday nuqsoni yo‘q mukammal daraja (C1).',
        },
        {
            'question': "[Writing Coherence] Akademik matnda «Xulosa qilib aytganda / Natijada» ma’nosidagi ibora qaysi?",
            'options': ['Di conseguenza / Pertanto', 'Al contrario', 'Nonostante ciò', 'Inizialmente'],
            'answer': 'Di conseguenza / Pertanto',
            'note': 'Pertanto = shuning uchun, natijada (rasmiy C1 bog‘lovchi).',
        },
        {
            'question': "[Speaking Idiom] «Acquisire consapevolezza» nimani anglatadi?",
            'options': ['Chuqur ongli tushuncha va xabardorlik hosil qilish', 'Barcha ma’lumotni unutish', 'Vaqtni behuda sarflash', 'Bahsdan qochish'],
            'answer': 'Chuqur ongli tushuncha va xabardorlik hosil qilish',
            'note': 'Consapevolezza = onglilik, anglab yetish.',
        },
        {
            'question': "[Error X-Ray] Passato prossimo va Essere moslashuvi to‘g‘ri berilgan gap qaysi?",
            'options': [
                'Giulia è arrivata in orario.',
                'Giulia è arrivato in orario.',
                'Giulia ha arrivata in orario.',
                'Giulia è arrivate in orario.',
            ],
            'answer': 'Giulia è arrivata in orario.',
            'note': '«arrivare» (kelmoq) Essere bilan tuslanadi va Giulia (ayol jinsi, birlik) uchun «arrivata» bo‘ladi!',
        },
    ],
    'uz': [
        {
            'question': '[Shevashunoslik] Xorazm (O‘g‘uz) lahjasida «Kelinglar, birga o‘rganamiz» jumlasi tabiiy qanday aytiladi?',
            'options': [
                'Galingla, birgalashib o‘rganjakmiz',
                'Kevottila, birga o‘qivomiz',
                'Keloptila, birga o‘qioptik',
                'Kelayaptilar, o‘qimoqdamiz',
            ],
            'answer': 'Galingla, birgalashib o‘rganjakmiz',
            'note': 'O‘g‘uz lahjasida so‘z boshidagi k -> g (kel -> gal) va kelasi zamon -jak/-ajak qo‘shimchasi faol qo‘llanadi.',
        },
        {
            'question': '[Hududiy Shevalar] Fe’lning «kelopti, boropti, aytopti» shakli qaysi hudud shevasiga xos?',
            'options': [
                'Samarqand–Buxoro shevasiga',
                'Xorazm shevasiga',
                'Faqat rasmiy hujjat uslubiga',
                'Qoraqalpoq tiliga',
            ],
            'answer': 'Samarqand–Buxoro shevasiga',
            'note': 'Samarqand va Buxoro qarluq shevalarida hozirgi zamon davom fe’li «-opti / -omman / -opsiz» shaklida aytiladi.',
        },
        {
            'question': '[Orfoepiya va Imlo] Qaysi qatorda X va H undoshlari ma’no farqlagan (paronim) juftlik to‘g‘ri berilgan?',
            'options': [
                'Shox (daraxt shoxi) — Shoh (podshoh)',
                'Xamma — Hamma (ikkalasi bir xil ma’no)',
                'Xozir — Hozir (ikkalasi to‘g‘ri imlo)',
                'Baxt — Baht (ikkalasi adabiy imlo)',
            ],
            'answer': 'Shox (daraxt shoxi) — Shoh (podshoh)',
            'note': 'Shox (novda) — chuqur til orqa X; Shoh (hukmdor) — bo‘g‘iz undoshi H bilan yoziladi va talaffuz qilinadi.',
        },
        {
            'question': '[Notiqlik va Uslub] «Fasohat bilan so‘zlamoq» iborasi nimani anglatadi?',
            'options': [
                'Tiniq, ravon, til me’yorlariga mos va ta’sirchan gapirmoq',
                'Juda baland ovozda baqirib gapirmoq',
                'Faqat chet so‘zlarni aralashtirib gapirmoq',
                'Jumlalarni yarim chala qoldirmoq',
            ],
            'answer': 'Tiniq, ravon, til me’yorlariga mos va ta’sirchan gapirmoq',
            'note': 'Fasohat — nutqning sofligi, ravonligi va go‘zal talaffuzi demakdir.',
        },
        {
            'question': '[Toshkent shevasi vs Adabiy til] Toshkent so‘zlashuv nutqidagi «Nima qivosiz?» so‘rog‘ining sof adabiy shakli qaysi?',
            'options': [
                'Nima qilyapsiz? (yoki Nima qilmoqdasiz?)',
                'Nima qilopsiz?',
                'Nima qilyabsiz?',
                'Nima qiljakmiz?',
            ],
            'answer': 'Nima qilyapsiz? (yoki Nima qilmoqdasiz?)',
            'note': 'Toshkent shevasidagi «-vosiz / -vomman / -votti» adabiy tilda «-yapsiz / -yapman / -yapti» me’yoriga to‘g‘ri keladi.',
        },
    ],
    'default': [
        {
            'question': '[30-Yillik Professor Metodikasi] Grammatik qoidani 2 daqiqada mukammal eslab qolishning oltin tartibi qaysi?',
            'options': [
                '1 jumlada mantiq -> [+ / - / ?] Oltin Formula -> 3 darajali jonli misol (A1-C2)',
                'Faqat uzun nazariy qoidalarni yodlash',
                'Lug‘atni kontekstsiz va misolsiz o‘qish',
                'Xatolarni tahlil qilmasdan keyingi mavzuga o‘tish',
            ],
            'answer': '1 jumlada mantiq -> [+ / - / ?] Oltin Formula -> 3 darajali jonli misol (A1-C2)',
            'note': 'Professor oltin qoidasi: Mantiq + Formula + Jonli kontekst!',
        },
        {
            'question': '[Vocabulary & Mnemonika] Yangi so‘zni uzoq muddatli xotiraga muhrlash uchun nima eng muhim?',
            'options': [
                'Tabiiy birikma (kollokatsiya) + yorqin assotsiatsiya (mnemonika) + jonli jumla',
                'So‘zni yolg‘iz o‘zini 50 marta ko‘chirib yozish',
                'Faqat tarjimasini ko‘rib chiqish',
                'Talaffuziga e’tibor bermaslik',
            ],
            'answer': 'Tabiiy birikma (kollokatsiya) + yorqin assotsiatsiya (mnemonika) + jonli jumla',
            'note': 'Ona tilida so‘zlar yakka emas, kollokatsiya (birikma) holida yashaydi.',
        },
        {
            'question': '[Speaking & Listening] "Shadowing" texnikasining asosiy vazifasi nima?',
            'options': [
                'Spikerning ohangi, urg‘usi va bog‘lama talaffuzini (connected speech) birga-bir qaytarib o‘zlashtirish',
                'Matnni ovozsiz ichida o‘qish',
                'Faqat grammatik test yechish',
                'So‘zlarni alifbo tartibida yodlash',
            ],
            'answer': 'Spikerning ohangi, urg‘usi va bog‘lama talaffuzini (connected speech) birga-bir qaytarib o‘zlashtirish',
            'note': 'Shadowing — eshitish va ravon talaffuzni bir vaqtda C1 darajaga olib chiqadi.',
        },
        {
            'question': '[Writing Coherence] Inshoning "Coherence & Cohesion" mezonini keskin oshiradigan usul qaysi?',
            'options': [
                'Har bir abzasni bitta aniq g‘oya (Topic Sentence), mantiqiy bog‘lovchilar va dalil bilan qurish',
                'Barcha fikrlarni bitta uzun abzasga yozish',
                'Mavzudan chetga chiqib, murakkab lekin ma’nosiz so‘zlar terish',
                'Xulosa qismini yozmaslik',
            ],
            'answer': 'Har bir abzasni bitta aniq g‘oya (Topic Sentence), mantiqiy bog‘lovchilar va dalil bilan qurish',
            'note': 'Topic Sentence + Evidence + Linker = Band 8.0+ abzas strukturasi.',
        },
        {
            'question': '[Error X-Ray] Xatolarni tuzatishning eng samarali usuli qaysi?',
            'options': [
                '❌ Asl xato -> ✅ To‘g‘ri variant -> 🌟 Native/C1 muqobil + 1 qator qoidani solishtirish',
                'Xatoni umuman e’tiborsiz qoldirish',
                'Sababini bilmasdan faqat to‘g‘ri javobni ko‘chirish',
                'Xato qilishdan qo‘rqib gapirmaslik',
            ],
            'answer': '❌ Asl xato -> ✅ To‘g‘ri variant -> 🌟 Native/C1 muqobil + 1 qator qoidani solishtirish',
            'note': 'Har bir xato — eng tez o‘sish nuqtasi!',
        },
    ],
}


EXAM_SIMULATION_PROMPTS: dict[str, dict[str, tuple[str, ...]]] = {
    'en': {
        'speaking': (
            "IELTS Speaking Part 2 Cue Card: Describe a skill you learned that has been very useful in your life. You should say: what the skill is, how you learned it, why it was challenging, and how it helps you today.",
            "IELTS Speaking Part 2 Cue Card: Describe a memorable conversation you had with a wise person. Explain who the person was, what you talked about, and why it influenced your thinking.",
            "IELTS Speaking Part 3 Discussion: How is artificial intelligence transforming education and language learning, and what skills will remain uniquely human?",
        ),
        'writing': (
            "IELTS Writing Task 2 (250+ words): Some people believe that learning a foreign language is best achieved through immersion in the country, while others argue that modern AI tutors and structured study are equally effective. Discuss both views and give your own opinion.",
            "IELTS Writing Task 2 (250+ words): In many cities, people spend increasing amounts of time commuting. What are the main causes of this problem, and what practical measures can governments and individuals take?",
            "IELTS Writing Task 1 Academic (150+ words): Summarize the key trends in remote work adoption between 2018 and 2026 across technology, education, and manufacturing sectors, highlighting the sharpest shifts.",
        ),
    },
    'ru': {
        'speaking': (
            "ТРКИ / CEFR Монолог (2 мин): Расскажите о книге или фильме, который сильно повлиял на ваше мировоззрение. Объясните главную идею и почему вы рекомендуете его другим.",
            "ТРКИ / CEFR Дискуссия: Как цифровые технологии меняют современное образование? Приведите аргументы «за» и «против».",
        ),
        'writing': (
            "ТРКИ / CEFR Эссе (200+ слов): Некоторые считают, что успех в карьере зависит прежде всего от знания иностранных языков, другие — от узкой специализации. Выскажите и обоснуйте свою точку зрения.",
            "Деловое письмо (150+ слов): Напишите официальное письмо в университет с просьбой предоставить подробную информацию о стипендиальной программе.",
        ),
    },
    'ar': {
        'speaking': (
            "محادثة شفهية (دقيقتان): تحدّث عن مدينة زرتها أو تتمنى زيارتها، واذكر معالمها الثقافية ولماذا تثير اهتمامك.",
            "مناقشة (CEFR): ما أهمية تعلّم اللغات الأجنبية في عصر الذكاء الاصطناعي؟",
        ),
        'writing': (
            "مقال أكاديمي (150–250 كلمة): اكتب مقالاً حول دور القراءة المستمرة في تنمية الفكر وبناء المجتمع.",
        ),
    },
    'tr': {
        'speaking': (
            "TÖMER Konuşma (2 dk): Hayatınızda unutamadığınız bir seyahati anlatın: nereye gittiniz, kimlerleydiniz ve size ne kattı?",
        ),
        'writing': (
            "TÖMER Kompozisyon (200+ kelime): Teknolojinin gençlerin iletişim alışkanlıkları üzerindeki olumlu ve olumsuz etkilerini tartışınız.",
        ),
    },
    'de': {
        'speaking': (
            "Goethe-Zertifikat Sprechen (2 Min.): Beschreiben Sie eine wichtige Entscheidung in Ihrem Leben und erklären Sie die Gründe sowie die Folgen.",
        ),
        'writing': (
            "Goethe / TestDaF Schreiben (200+ Wörter): Sollten Universitäten mehr Online-Kurse statt Präsenzveranstaltungen anbieten? Diskutieren Sie Vor- und Nachteile.",
        ),
    },
    'ko': {
        'speaking': (
            "TOPIK 말하기 (2분): 한국어를 배우게 된 계기와 앞으로 한국어를 어떻게 활용하고 싶은지 구체적으로 말해 보세요.",
        ),
        'writing': (
            "TOPIK II 쓰기 54번 (200~300자/단어): 현대 사회에서 평생 교육이 왜 중요한지 자신의 의견을 논리적으로 서술하십시오.",
        ),
    },
    'fr': {
        'speaking': (
            "DELF / DALF Production orale (2 min): Présentez un projet professionnel ou personnel qui vous tient à cœur et expliquez vos étapes pour le réaliser.",
        ),
        'writing': (
            "DELF / DALF Essai argumenté (200+ mots): Le télétravail représente-t-il l'avenir du monde professionnel ? Justifiez votre réponse avec des exemples précis.",
        ),
    },
    'es': {
        'speaking': (
            "DELE Expresión oral (2 min): Habla sobre una tradición cultural importante de tu país y explica por qué sigue siendo relevante hoy en día.",
        ),
        'writing': (
            "DELE Ensayo (200+ palabras): ¿Crees que las redes sociales acercan o alejan a las personas? Expón tus argumentos con ejemplos claros.",
        ),
    },
    'zh': {
        'speaking': (
            "HSK 口语 (2分钟): 请谈一谈你最喜欢的一门技能或爱好，说明你是如何学会的以及它给你带来的收获。",
        ),
        'writing': (
            "HSK 写作: 请以“科技让生活更便利还是更忙碌？”为题，写一篇结构清晰的短文并给出具体例子。",
        ),
    },
    'ja': {
        'speaking': (
            "JLPT 会話練習 (2分): あなたが将来挑戦してみたい仕事や目標について、理由と具体的な計画を話してください。",
        ),
        'writing': (
            "日本語作文: 「外国語を学ぶことの価値」について、自分の経験や具体例を交えて意見を述べてください。",
        ),
    },
    'it': {
        'speaking': (
            "CILS / CELI Orale (2 min): Racconta un'esperienza che ti ha aiutato a crescere personalmente e spiega cosa hai imparato.",
        ),
        'writing': (
            "CILS / CELI Tema (200+ parole): Quali sono i vantaggi e gli svantaggi della vita nelle grandi città rispetto ai piccoli centri?",
        ),
    },
    'uz': {
        'speaking': (
            "Milliy Sertifikat / Notiqlik (2 daqiqa): «Yoshlar tarbiyasida kitobxonlik va ona tiliga hurmatning o‘rni» mavzusida adabiy va ta’sirchan nutq so‘zlang.",
            "Sheva va Adabiy Til Tahlili (2 daqiqa): O‘zingiz bilgan hududiy shevaning o‘ziga xos jihatlarini adabiy me’yor bilan taqqoslab misollar keltiring.",
        ),
        'writing': (
            "Milliy Sertifikat Esse (250+ so‘z): Sun’iy intellekt va raqamli texnologiyalar rivojlanayotgan davrda ona tilining sofligini saqlash uchun qanday amaliy choralar zarur?",
        ),
    },
    'default': {
        'speaking': (
            "CEFR Speaking Mock (2 min): Describe a meaningful goal you are working toward right now, why it matters to you, and what steps you take every week.",
        ),
        'writing': (
            "CEFR Academic Writing Mock (200–250 words): Discuss how technology has changed the way people learn new skills. Support your opinion with concrete examples.",
        ),
    },
}


DICTATION_BANK: dict[str, tuple[tuple[str, str], ...]] = {
    'en': (
        ("Consistent daily practice builds lasting fluency.", "Muntazam kundalik mashq barqaror ravonlikni yaratadi."),
        ("Although the problem seemed complex, we found a pragmatic solution.", "Muammo murakkab ko‘rinsa-da, biz amaliy yechim topdik."),
        ("Artificial intelligence is rapidly reshaping how students learn languages.", "Sun’iy intellekt talabalarning til o‘rganish usulini tez o‘zgartirmoqda."),
        ("Could you articulate your main argument with a concrete example?", "Asosiy dalilingizni aniq misol bilan ravon ifodalay olasizmi?"),
        ("Meticulous attention to pronunciation improves both listening and speaking.", "Talaffuzga sinchkov e’tibor ham tinglash, ham gapirishni yaxshilaydi."),
    ),
    'ru': (
        ("Регулярная практика каждый день помогает говорить свободно и уверенно.", "Har kungi muntazam mashq erkin va ishonchli gapirishga yordam beradi."),
        ("Несмотря на сложную задачу, мы нашли простое и эффективное решение.", "Murakkab vazifaga qaramay, biz sodda va samarali yechim topdik."),
        ("Чтение качественной литературы значительно расширяет словарный запас.", "Sifatli adabiyot o‘qish so‘z boyligini sezilarli kengaytiradi."),
    ),
    'ar': (
        ("الممارسة اليومية المستمرة تصنع الطلاقة في اللغة.", "Muntazam kundalik amaliyot tilda ravonlikni yaratadi."),
        ("القراءة تفتح آفاقاً جديدة للمعرفة والتفكير.", "Mutolaa bilim va tafakkur uchun yangi ufqlarni ochadi."),
        ("التعلم بالصبر والانضباط يقود إلى النجاح.", "Sabr va intizom bilan o‘rganish muvaffaqiyatga yetaklaydi."),
    ),
    'tr': (
        ("Düzenli pratik yapmak yabancı dilde akıcılık kazandırır.", "Muntazam amaliyot xorijiy tilda ravonlik beradi."),
        ("Kitap okumak kelime hazinemizi ve düşünce gücümüzü geliştirir.", "Kitob o‘qish so‘z boyligimiz va fikrlash kuchimizni rivojlantiradi."),
        ("Bugün öğrendiğimiz yeni ifadeleri günlük konuşmada kullanalım.", "Bugun o‘rgangan yangi iboralarni kundalik nutqda qo‘llaylik."),
    ),
    'de': (
        ("Regelmäßiges Üben führt schnell zu spürbaren Fortschritten.", "Muntazam mashq tezda sezilarli natijalarga olib keladi."),
        ("Obwohl die Grammatik anspruchsvoll ist, bleibt die Logik sehr klar.", "Grammatika murakkab bo‘lsa-da, mantiqi juda aniq."),
        ("Gutes Zuhören ist der Schlüssel zu einer natürlichen Aussprache.", "Yaxshi tinglash tabiiy talaffuzning kalitidir."),
    ),
    'ko': (
        ("매일 꾸준히 연습하면 한국어 실력이 빠르게 늡니다.", "Har kuni muntazam mashq qilsangiz koreys tili mahoratingiz tez o‘sadi."),
        ("새로운 표현을 문장 속에서 직접 사용해 보세요.", "Yangi iboralarni gap ichida bevosita qo‘llab ko‘ring."),
        ("정확한 발음으로 천천히 따라 읽는 것이 중요합니다.", "Aniq talaffuz bilan sekin takrorlab o‘qish muhimdir."),
    ),
    'fr': (
        ("La pratique quotidienne est la clé d'une expression fluide.", "Kundalik amaliyot ravon nutqning kalitidir."),
        ("Écouter attentivement améliore la prononciation et la compréhension.", "Diqqat bilan tinglash talaffuz va tushunishni yaxshilaydi."),
        ("Chaque erreur est une occasion précieuse de progresser.", "Har bir xato o‘sish uchun qimmatli imkoniyatdir."),
    ),
    'es': (
        ("La práctica diaria constante mejora la fluidez rápidamente.", "Doimiy kundalik mashq ravonlikni tez yaxshilaydi."),
        ("Escuchar con atención ayuda a dominar el ritmo natural del idioma.", "Diqqat bilan tinglash tilning tabiiy ritmini egallashga yordam beradi."),
        ("Leer en voz alta fortalece la memoria y la pronunciación.", "Ovoz chiqarib o‘qish xotira va talaffuzni mustahkamlaydi."),
    ),
    'zh': (
        ("每天坚持练习可以迅速提高语言表达能力。", "Har kuni muntazam mashq til ifoda qobiliyatini tez oshiradi."),
        ("认真听录音并大声跟读有助于改善发音。", "Audioni diqqat bilan eshitib ovoz chiqarib takrorlash talaffuzni yaxshilaydi."),
        ("积累常用搭配让表达更加自然地道。", "Ko‘p ishlatiladigan birikmalarni to‘plash nutqni tabiiy qiladi."),
    ),
    'ja': (
        ("毎日の継続的な練習が自然な会話力を育てます。", "Har kungi uzluksiz mashq tabiiy suhbat qobiliyatini o‘stiradi."),
        ("よく聞いて声に出して繰り返すことが大切です。", "Yaxshilab eshitib ovoz chiqarib takrorlash muhimdir."),
        ("新しい表現は例文と一緒に覚えると忘れにくいです。", "Yangi iboralarni misol gap bilan yodlasangiz unutilmaydi."),
    ),
    'it': (
        ("La pratica costante ogni giorno sviluppa una vera padronanza.", "Har kungi doimiy mashq haqiqiy mahoratni rivojlantiradi."),
        ("Ascoltare con attenzione migliora subito la pronuncia.", "Diqqat bilan tinglash talaffuzni darhol yaxshilaydi."),
        ("Ogni nuova parola arricchisce il nostro modo di pensare.", "Har bir yangi so‘z fikrlash tarzimizni boyitadi."),
    ),
    'uz': (
        ("Assalomu alaykum! Bugun adabiy talaffuz va ravon nutq qoidalarini birga mashq qilamiz.", "Adabiy talaffuz va salomlashish me’yori"),
        ("Muntazam mutolaa insonning tafakkurini boyitadi va so‘z boyligini kengaytiradi.", "Notiqlik va so‘z boyligi"),
        ("Har bir fikrni lo‘nda, mantiqiy va tiniq ifodalash yuksak madaniyat belgisidir.", "Akademik va mantiqiy nutq"),
        ("Toshkent, Vodiy, Samarqand va Xorazm shevalari ona tilimizning bebaho xazinasidir.", "O‘zbek shevalari boyligi"),
        ("To‘g‘ri urg‘u va ravon ohang tinglovchining e’tiborini bir zumda jalb qiladi.", "Urg‘u va ohang siri"),
    ),
    'default': (
        ("Daily listening and dictation practice builds accurate comprehension.", "Kundalik tinglash va diktant aniq tushunishni shakllantiradi."),
        ("Clear pronunciation starts with careful listening.", "Aniq talaffuz sinchkov tinglashdan boshlanadi."),
        ("Every mistake reviewed becomes a permanent strength.", "Tahlil qilingan har bir xato doimiy kuchga aylanadi."),
    ),
}
