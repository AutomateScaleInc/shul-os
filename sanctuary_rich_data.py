#!/usr/bin/env python3
"""
Torah Sanctuary — Rich Visual Atlas:
- 12 Sacred Jewish Symbols (with inline vector SVG emblems, Hebrew names, verses & modern meaning)
- 12 Main Torah & Tanakh Characters (with Hebrew meanings, archetypes, Rashi/Sages & "In Today's Terms")
- Story Enrichment Map (linking all 16 stories to museum-grade illuminated artwork, characters,
  symbols, and concrete "Applying It in Today's Terms" modern takeaways)
- 7-Slide Full-Screen Rabbi & Synagogue Presentation Deck Builder
"""

import re
import torah_db

SYMBOLS = [
    {
        "slug": "sefer-torah",
        "name": "Sefer Torah (Torah Scroll)",
        "he_name": "סֵפֶר תּוֹרָה",
        "source_ref": "Deuteronomy 31:19 · Proverbs 3:18",
        "art": "/art/sacred-symbols.jpg",
        "meaning": "The Five Books of Moses handwritten by a trained scribe (Sofer) with quill and ink on parchment — the living covenant and heartbeat of Jewish continuity across 3,300 years.",
        "classical": "The Talmud (Menachot 30a) teaches that even a single missing letter renders a scroll incomplete — symbolizing that every single person in the community is indispensable.",
        "today": "In an age of disposable feeds and fleeting hot takes, the Torah Scroll anchors us to timeless wisdom, patient study, and the discipline of reading carefully before reacting.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="14" y="14" width="36" height="36" rx="3"/><line x1="14" y1="8" x2="14" y2="56"/><line x1="50" y1="8" x2="50" y2="56"/><circle cx="14" cy="7" r="2.5" fill="currentColor"/><circle cx="50" cy="7" r="2.5" fill="currentColor"/><circle cx="14" cy="57" r="2.5" fill="currentColor"/><circle cx="50" cy="57" r="2.5" fill="currentColor"/><line x1="22" y1="24" x2="42" y2="24"/><line x1="22" y1="32" x2="42" y2="32"/><line x1="22" y1="40" x2="36" y2="40"/></svg>""",
    },
    {
        "slug": "menorah",
        "name": "Seven-Branched Menorah",
        "he_name": "מְנוֹרָה",
        "source_ref": "Exodus 25:31-40 · Zechariah 4:6",
        "art": "/art/terumah-seven-branch-menorah.jpg",
        "meaning": "Hammered from a single solid piece of pure gold in the Mishkan and Temple, its seven branches radiate outward from one central shaft — light spreading from unity into the world.",
        "classical": "The Talmud (Shabbat 22b) notes God does not need physical light; rather, the Menorah is testimony to all humanity that Divine wisdom dwells among people who kindle light for others.",
        "today": "Notice the Menorah's windows in the Temple were narrow inside and wide outside — designed to shine light OUT into the world. Real leadership and faith don't hoard warmth; they brighten dark rooms.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="32" y1="14" x2="32" y2="54"/><path d="M10 18 C10 38, 54 38, 54 18"/><path d="M17 18 C17 32, 47 32, 47 18"/><path d="M24 18 C24 27, 40 27, 40 18"/><line x1="20" y1="54" x2="44" y2="54"/><circle cx="10" cy="14" r="1.8" fill="currentColor"/><circle cx="17" cy="14" r="1.8" fill="currentColor"/><circle cx="24" cy="14" r="1.8" fill="currentColor"/><circle cx="32" cy="10" r="2" fill="currentColor"/><circle cx="40" cy="14" r="1.8" fill="currentColor"/><circle cx="47" cy="14" r="1.8" fill="currentColor"/><circle cx="54" cy="14" r="1.8" fill="currentColor"/></svg>""",
    },
    {
        "slug": "luchot",
        "name": "The Two Tablets (Luchot)",
        "he_name": "לוּחוֹת הַבְּרִית",
        "source_ref": "Exodus 20:1-14 · Exodus 34:1",
        "art": "/art/sinai-tablets.jpg",
        "meaning": "Two equal stone tablets pairing duties to God (1–5) directly across from duties to fellow human beings (6–10) — proving spirituality and ethics are inseparable.",
        "classical": "Both the broken pieces of the first Tablets and the whole Second Tablets rested together inside the Ark (Berakhot 8b) — honoring resilience and repair.",
        "today": "You cannot claim to be spiritual while cutting corners on honesty, kindness, or respect for people. And carrying scars from past mistakes doesn't disqualify you — repaired wholeness is sacred.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M10 52 V22 A10 10 0 0 1 30 22 V52 Z"/><path d="M34 52 V22 A10 10 0 0 1 54 22 V52 Z"/><line x1="16" y1="26" x2="24" y2="26"/><line x1="16" y1="33" x2="24" y2="33"/><line x1="16" y1="40" x2="24" y2="40"/><line x1="40" y1="26" x2="48" y2="26"/><line x1="40" y1="33" x2="48" y2="33"/><line x1="40" y1="40" x2="48" y2="40"/></svg>""",
    },
    {
        "slug": "shofar",
        "name": "The Shofar (Ram's Horn)",
        "he_name": "שׁוֹפָר",
        "source_ref": "Genesis 22:13 · Leviticus 23:24 · Exodus 19:19",
        "art": "/art/akedah-moriah.jpg",
        "meaning": "An unadorned ram's horn sounded at Sinai, on Rosh Hashanah, and at the close of Yom Kippur — an unpolished cry straight from the heart without words.",
        "classical": "Rambam (Laws of Teshuvah 3:4) writes: the Shofar calls out, 'Sleepers, awake from your slumber! Examine your deeds, remember your Creator, and return to who you truly are.'",
        "today": "The Shofar is a spiritual alarm clock against living on autopilot — waking us up from distraction, phone-scrolling, and routine to reconnect with what actually matters.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.4"><path d="M12 44 C22 44, 34 38, 48 18 C52 24, 54 30, 50 35 C38 46, 24 50, 12 48 Z"/><path d="M52 14 C56 12, 58 10, 58 10" stroke-linecap="round"/><path d="M55 20 C59 20, 61 20, 61 20" stroke-linecap="round"/></svg>""",
    },
    {
        "slug": "shabbat-candles",
        "name": "Shabbat Candles (Nerot Shabbat)",
        "he_name": "נֵרוֹת שַׁבָּת",
        "source_ref": "Genesis 2:1-3 · Exodus 20:8 · Deuteronomy 5:12",
        "art": "/art/shabbat-table-candles.jpg",
        "meaning": "Two candles lit before Friday sunset representing Zakhor ('Remember' Shabbat) and Shamor ('Guard' Shabbat) — bringing Shalom Bayit (peace in the home).",
        "classical": "Abraham Joshua Heschel called Shabbat 'a palace in time' — the very first thing declared holy in the Torah is not a building, but a day of rest and presence.",
        "today": "In a 24/7 always-on economy of notifications and burnout, lighting Shabbat candles draws a sacred boundary: one day every week where your worth isn't measured by productivity, emails, or status.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M22 14 C19 19, 19 23, 22 25 C25 23, 25 19, 22 14 Z" fill="currentColor"/><path d="M42 14 C39 19, 39 23, 42 25 C45 23, 45 19, 42 14 Z" fill="currentColor"/><rect x="18" y="27" width="8" height="24" rx="1.5"/><rect x="38" y="27" width="8" height="24" rx="1.5"/><line x1="13" y1="53" x2="31" y2="53"/><line x1="33" y1="53" x2="51" y2="53"/></svg>""",
    },
    {
        "slug": "jacobs-ladder",
        "name": "Jacob's Ladder (Sulam Ya'akov)",
        "he_name": "סֻלָּם יַעֲקֹב",
        "source_ref": "Genesis 28:12-16 (Parashat Vayetzei)",
        "art": "/art/jacobs-ladder.jpg",
        "meaning": "A bridge rooted firmly on earth whose top reaches the heavens, with angels ascending and descending — linking daily earthly life with higher purpose.",
        "classical": "Classic gematria notes Sulam (ladder = 130) equals Sinai (= 130), and angels ascend first because spiritual elevation begins with concrete human choices down on earth.",
        "today": "You don't have to escape your job, city, or responsibilities to live a spiritual life. Keep your feet planted on the ground while aiming your integrity and vision toward heaven — one rung at a time.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="22" y1="8" x2="18" y2="56"/><line x1="42" y1="8" x2="46" y2="56"/><line x1="21.5" y1="16" x2="42.5" y2="16"/><line x1="21" y1="26" x2="43" y2="26"/><line x1="20" y1="36" x2="44" y2="36"/><line x1="19" y1="46" x2="45" y2="46"/></svg>""",
    },
    {
        "slug": "burning-bush",
        "name": "The Burning Bush (HaSneh)",
        "he_name": "הַסְּנֶה הַבּוֹעֵר",
        "source_ref": "Exodus 3:2-14",
        "art": "/art/burning-bush.jpg",
        "meaning": "A humble desert thornbush blazing with fire yet never consumed — God's declaration of enduring solidarity with the humble and persecuted.",
        "classical": "Midrash Shemot Rabbah (2:5) teaches God chose a lowly thornbush over a towering cedar to show: 'I am with them in their distress' — and the flame of Jewish identity endures every storm.",
        "today": "Real calling rarely starts with a spotlight; it starts when you slow down enough to 'turn aside and notice' something quiet others walked right past — and care enough to step up.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M32 10 C24 22, 20 30, 26 40 C22 36, 16 39, 18 46 C22 52, 42 52, 46 46 C48 39, 42 36, 38 40 C44 30, 40 22, 32 10 Z"/><path d="M32 24 C29 30, 29 35, 32 39 C35 35, 35 30, 32 24 Z" fill="currentColor"/></svg>""",
    },
    {
        "slug": "rainbow-covenant",
        "name": "The Rainbow Covenant (Keshet)",
        "he_name": "קֶשֶׁת בֶּעָנָן",
        "source_ref": "Genesis 9:12-17",
        "art": "/art/noah-rainbow.jpg",
        "meaning": "God's universal covenant with Noah and every living creature on earth — turning a hunter's bow (keshet) upward away from earth as an eternal emblem of peace and mercy.",
        "classical": "Ramban notes the bow points upward, away from humanity, like a warrior laying down a weapon in lasting peace; Jewish law recites a dedicated blessing upon seeing a rainbow.",
        "today": "A rainbow only appears when sunlight shines through rain clouds — reminding us that beauty and renewal emerge through adversity, and that all humanity shares stewardship of one fragile planet.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M10 46 A22 22 0 0 1 54 46"/><path d="M17 46 A15 15 0 0 1 47 46"/><path d="M24 46 A8 8 0 0 1 40 46"/><line x1="8" y1="48" x2="56" y2="48"/></svg>""",
    },
    {
        "slug": "etz-chaim",
        "name": "Tree of Life (Etz Chaim)",
        "he_name": "עֵץ חַיִּים",
        "source_ref": "Genesis 2:9 · Proverbs 3:18",
        "art": "/art/ruth-harvest.jpg",
        "meaning": "Sung every Shabbat as the Torah returns to the Ark: 'It is a Tree of Life to those who hold fast to it, and all its paths are peace.'",
        "classical": "The wooden rollers of every Torah scroll are themselves called Atzei Chaim ('Trees of Life') — teaching that Torah is not frozen stone, but a living, fruit-bearing organism.",
        "today": "Strong trees grow deep roots before they grow wide branches. Deep roots in values, family, and heritage give us the stability to bend without breaking in modern winds.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="32" y1="26" x2="32" y2="54"/><path d="M32 42 L22 32 M32 38 L42 28"/><circle cx="32" cy="20" r="11"/><path d="M22 54 C26 50, 38 50, 42 54"/></svg>""",
    },
    {
        "slug": "mezuzah",
        "name": "Mezuzah (Doorpost Scroll)",
        "he_name": "מְזוּזָה",
        "source_ref": "Deuteronomy 6:9 · Deuteronomy 11:20",
        "art": "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg",
        "meaning": "Handwritten parchment of the Shema placed slanted on the doorpost — sanctifying the threshold between private home and public world.",
        "classical": "Why slanted? A loving compromise between Rashi (vertical) and his grandson Rabbeinu Tam (horizontal) — teaching that peaceful harmony in a home outweighs winning every argument!",
        "today": "Touching the Mezuzah as you cross your doorway is a daily mindfulness reset: carry integrity and compassion from home out into the workplace, and leave stress at the door when returning to family.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="24" y="10" width="16" height="44" rx="5" transform="rotate(-14 32 32)"/><line x1="28" y1="22" x2="36" y2="20"/><line x1="29" y1="30" x2="37" y2="28"/><line x1="30" y1="38" x2="38" y2="36"/></svg>""",
    },
    {
        "slug": "magen-david",
        "name": "Magen David (Star of David)",
        "he_name": "מָגֵן דָּוִד",
        "source_ref": "Psalm 18:3 · II Samuel 22:3",
        "art": "/art/david-harp.jpg",
        "meaning": "Two interlocking triangles — one pointing heavenward (human striving upward), one pointing earthward (Divine blessing flowing down) — symbolizing protection, unity, and Jewish peoplehood.",
        "classical": "The six outer points with the seventh center recall the six days of Creation surrounding the heart of Shabbat.",
        "today": "True resilience is never solitary — the interlocking geometry reminds us that community, mutual responsibility (Arvut), and shared purpose hold us strong together.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><polygon points="32,8 52,44 12,44"/><polygon points="32,56 52,20 12,20"/></svg>""",
    },
    {
        "slug": "tzitzit",
        "name": "Tallit & Tzitzit (Fringes)",
        "he_name": "טַלִּית וְצִיצִית",
        "source_ref": "Numbers 15:37-41",
        "art": "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",
        "meaning": "Knotted fringes on the four corners of a garment — a visual reminder of the 613 mitzvot (gematria of Tzitzit 600 + 8 strings + 5 knots = 613) and moral clarity.",
        "classical": "The Talmud (Menachot 43b) notes the thread of tekhelet (sky-blue) recalls the sea, which recalls the sky, which recalls the Throne of Glory — lifting our eyes above impulse.",
        "today": "Like tying a string around your finger for what truly counts, Tzitzit teaches habit design: put visible reminders of your core values right in your line of sight before you make tough choices.",
        "svg": """<svg viewBox="0 0 64 64" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="12" y="14" width="40" height="28" rx="3"/><line x1="12" y1="21" x2="52" y2="21"/><line x1="12" y1="35" x2="52" y2="35"/><line x1="16" y1="42" x2="14" y2="56"/><line x1="20" y1="42" x2="20" y2="56"/><line x1="44" y1="42" x2="44" y2="56"/><line x1="48" y1="42" x2="50" y2="56"/></svg>""",
    },
]

CHARACTERS = [
    {
        "slug": "abraham-sarah",
        "name": "Abraham & Sarah",
        "he_name": "אַבְרָהָם וְשָׂרָה",
        "he_meaning": "Father of Many Nations & Princess",
        "archetype": "Pioneers of Chesed (Loving-Kindness) & Moral Courage",
        "era": "Patriarchs & Matriarchs · Genesis 12–25",
        "refs": "Genesis 12:1-3; 18:1-33; 22:1-19",
        "art": "/art/abraham-stars.jpg",
        "traits": ["Radical Hospitality", "Ethical Monotheism", "Courage to Stand Alone", "Advocacy for Justice"],
        "story": "Called by God with 'Lech Lecha' to leave everything familiar and become a blessing to all families of the earth. They pitched their tent open on all four sides to welcome dusty strangers, taught ethical monotheism in Haran and Canaan, and Abraham even dared argue with God for justice in Sodom.",
        "sages_say": "Rashi (Genesis 12:5) highlights that Abraham welcomed the men and Sarah welcomed the women; the Talmud (Shabbat 127a) learns from Abraham pausing his vision of God to serve guests that hospitality to people is greater than welcoming the Divine Presence.",
        "today": "In a polarized, lonely modern world, Abraham and Sarah model counter-cultural warmth: build an 'open-tent' home and workplace where outsiders feel genuinely seen, and never stay silent when fairness is at stake.",
    },
    {
        "slug": "isaac-rebecca",
        "name": "Isaac & Rebecca",
        "he_name": "יִצְחָק וְרִבְקָה",
        "he_meaning": "He Will Laugh & Captivating/Unifying",
        "archetype": "Quiet Depth, Inner Strength & Generous Initiative",
        "era": "Patriarchs & Matriarchs · Genesis 21–28",
        "refs": "Genesis 22:1-19; 24:1-67; 26:12-25",
        "art": "/art/abraham-stars.jpg",
        "traits": ["Quiet Perseverance", "Digging Deep Wells", "Generosity in Action", "Peacemaking"],
        "story": "Isaac — survivor of Mount Moriah — never leaves the Land of Israel; instead of fighting when neighbors plug his wells, he calmly digs new ones until he reaches 'Rechovot' (room for all). Rebecca proves her character at the well by eagerly drawing water not just for a tired traveler, but for all ten thirsty camels.",
        "sages_say": "Ramban teaches that Isaac re-digging his father's stopped-up wells symbolizes preserving heritage across generations; Rebecca's kindness to animals became the timeless test of true character.",
        "today": "Not every leader shouts. Isaac teaches sustainable grit — don't waste your life fighting over plugged wells; keep digging deeper until you create space for everyone. And Rebecca reminds us character shows up in how you treat those who can't pay you back.",
    },
    {
        "slug": "jacob-rachel-leah",
        "name": "Jacob (Israel), Rachel & Leah",
        "he_name": "יַעֲקֹב (יִשְׂרָאֵל), רָחֵל וְלֵאָה",
        "he_meaning": "God-Wrestler · Ewe · Weary/Devoted",
        "archetype": "Transformation Through Struggle & Family Resilience",
        "era": "This Week's Parashah (Vayetzei) · Genesis 25–49",
        "refs": "Genesis 28:10-33:11 (Parashat Vayetzei & Vayishlach)",
        "art": "/art/jacobs-ladder.jpg",
        "traits": ["Wrestling with Purpose", "Unconditional Compassion", "Gratitude (Judah/Hod)", "Reconciliation"],
        "story": "Fleeing family conflict, Jacob dreams of the Ladder reaching heaven at Beit El, labors fourteen years out of love for Rachel, builds the twelve tribes of Israel with Leah and Rachel, wrestles the angel until dawn to become 'Israel', and bravely reconciles with his brother Esau. Leah names Judah ('Gratitude'), and Rachel's selfless compassion protects her sister's dignity.",
        "sages_say": "Midrash Eicha Rabbah recounts that in Israel's darkest hour, it was Rachel's quiet mercy — sharing her secret wedding signs so Leah wouldn't be shamed — that moved heaven to promise 'your children will return to their borders.'",
        "today": "None of us comes from a flawless family or a straight career path. Jacob-Israel shows you can wrestle with your hardest nights, carry a limp, and still grow into someone who heals old rifts and builds a lasting legacy.",
    },
    {
        "slug": "joseph",
        "name": "Joseph (Yosef HaTzaddik)",
        "he_name": "יוֹסֵף הַצַּדִּיק",
        "he_meaning": "May God Add / Increase",
        "archetype": "Integrity Under Pressure, Visionary Strategy & Forgiveness",
        "era": "Genesis 37–50",
        "refs": "Genesis 37:3; 41:1-45; 45:1-15; 50:20",
        "art": "/art/joseph-egypt.jpg",
        "traits": ["Unshakeable Integrity", "Strategic Foresight", "Resilience in Crisis", "Radical Forgiveness"],
        "story": "Betrayed by his brothers, sold into slavery, and falsely imprisoned in Egypt, Joseph refuses bitterness or compromise. Interpreting Pharaoh's dreams, he saves the region from seven years of famine — and when his brothers stand helpless before him, he chooses healing over revenge: 'You meant it for harm, yet God wove it for good, to save many lives.'",
        "sages_say": "Sforno celebrates Joseph's restraint when holding absolute power as a pinnacle of human nobility; Rambam points to Judah defending Benjamin as the ultimate proof of genuine Teshuvah.",
        "today": "Joseph is the Torah's ultimate executive & crisis-leader archetype: stay ethical when nobody is watching, prepare during fat years for lean years, and refuse to let past betrayals turn you into a bitter person.",
    },
    {
        "slug": "moses",
        "name": "Moses (Moshe Rabbeinu)",
        "he_name": "מֹשֶׁה רַבֵּינוּ",
        "he_meaning": "Drawn from the Water · Our Teacher",
        "archetype": "Humble Servant-Leader, Emancipator & Lawgiver",
        "era": "Exodus · Leviticus · Numbers · Deuteronomy",
        "refs": "Exodus 2–3; 14; 19–20; 32–34; Numbers 12:3; Deuteronomy 34",
        "art": "/art/burning-bush.jpg",
        "traits": ["Deep Humility", "Moral Outrage Against Injustice", "Fierce Loyalty to His People", "Lifelong Teacher"],
        "story": "Saved from the Nile by five brave women, raised in Pharaoh's palace yet refusing to ignore Hebrew slaves' pain, Moses answers God at the Burning Bush despite a speech impediment. He leads Israel from slavery to Sinai, pleads 'erase me from Your book' to save his people after the Golden Calf, and gives his final charge: 'Choose life!'",
        "sages_say": "The Torah's highest praise of Moses isn't his miracles — it's Numbers 12:3: 'Moses was the most humble person on the face of the earth.' That's why Jews call him 'Moshe Rabbeinu' — Moses Our Teacher, never 'King Moses.'",
        "today": "True leadership isn't charisma or ego. Notice Moses stammered, doubted himself, and took advice from his father-in-law Jethro on delegating! Great leaders share credit, defend their team when things go wrong, and measure success by the teachers they leave behind.",
    },
    {
        "slug": "miriam-aaron",
        "name": "Miriam & Aaron",
        "he_name": "מִרְיָם וְאַהֲרֹן",
        "he_meaning": "Prophetess of Hope & Pursuer of Peace",
        "archetype": "Joyful Resilience (Miriam) & Peacemaking (Aaron)",
        "era": "Exodus & Wilderness Journey",
        "refs": "Exodus 2:4-8; 15:20-21; Numbers 6:24-26; Pirkei Avot 1:12",
        "art": "/art/exodus-sea.jpg",
        "traits": ["Foresight & Faith", "Musical Joy", "Priestly Blessing", "Pursuing Peace"],
        "story": "As a young girl, Miriam watched over baby Moses in the Nile and boldly arranged for his mother to raise him; at the Sea of Reeds she brought timbrels packed in advance in Egypt because she *knew* there would be a miracle to celebrate! Aaron, the first High Priest, blessed Israel daily with peace and walked between quarreling neighbors to reconcile them.",
        "sages_say": "Pirkei Avot 1:12 immortalizes Aaron: 'Be of the disciples of Aaron — loving peace and pursuing peace, loving humanity and drawing them close to Torah.' And the Talmud credits the sustained well of water in the desert to Miriam's merit.",
        "today": "Miriam teaches packing your tambourine *before* the breakthrough arrives — bringing hope into dark seasons. Aaron teaches active peacemaking: don't just wish for peace passively; build bridges between people who stopped talking.",
    },
    {
        "slug": "joshua-caleb",
        "name": "Joshua & Caleb",
        "he_name": "יְהוֹשֻׁעַ וְכָלֵב",
        "he_meaning": "God Saves & Whole-Hearted",
        "archetype": "Moral Courage Against the Crowd",
        "era": "Wilderness & Entry to the Land · Numbers & Joshua",
        "refs": "Numbers 13:30; 14:6-9; Joshua 1:6-9",
        "art": "/art/promised-land.jpg",
        "traits": ["Independent Thinking", "Calm Under Panic", "Loyal Mentorship", "Stepping Into Leadership"],
        "story": "When ten scouts spread panic across the camp claiming 'we looked like grasshoppers,' Caleb quieted the crowd and stood with Joshua: 'We can surely go up and succeed!' Joshua served Moses faithfully for forty years before hearing God's charge: 'Chazak v'Ematz — Be strong and courageous!'",
        "sages_say": "Numbers 14:24 praises Caleb for having 'a different spirit' (ruach acheret) — the strength to resist groupthink without losing compassion for his community.",
        "today": "In an era of viral panic, doomscrolling, and herd mentality, Joshua and Caleb model grounded optimism: look squarely at real obstacles without shrinking yourself into a 'grasshopper.'",
    },
    {
        "slug": "ruth-boaz",
        "name": "Ruth & Boaz",
        "he_name": "רוּת וּבֹעַז",
        "he_meaning": "Companion/Friendship & In Him Is Strength",
        "archetype": "Quiet Everyday Loving-Kindness (Chesed) & Dignity",
        "era": "Period of the Judges · Book of Ruth (Read on Shavuot)",
        "refs": "Ruth 1:16-17; 2:1-16; 4:13-22",
        "art": "/art/ruth-harvest.jpg",
        "traits": ["Fierce Loyalty", "Welcoming the Stranger", "Dignified Charity", "Quiet Integrity"],
        "story": "Refusing to abandon her bereaved mother-in-law Naomi, Moabite-born Ruth chooses Jewish belonging out of pure love ('Your people shall be my people'). In Bethlehem's barley fields, Boaz greets workers warmly, protects Ruth's dignity while leaving extra grain quietly, and marries her — becoming the great-grandparents of King David.",
        "sages_say": "Midrash Ruth Rabbah teaches the entire Book of Ruth exists to show the immeasurable power of quiet acts of kindness — and why Shavuot pairs Mount Sinai's laws with Ruth's tender heart.",
        "today": "How you help someone matters as much as *that* you help. Boaz and Ruth show that real generosity preserves the other person's dignity, and that welcoming newcomers enriches the whole community for generations.",
    },
    {
        "slug": "king-david",
        "name": "King David",
        "he_name": "דָּוִד הַמֶּלֶךְ",
        "he_meaning": "Beloved",
        "archetype": "Poet-Warrior, Sweet Singer of Psalms & Honest Repentance",
        "era": "United Monarchy · I & II Samuel · Psalms",
        "refs": "I Samuel 16–17; II Samuel 12; Psalm 23; Psalm 51",
        "art": "/art/david-harp.jpg",
        "traits": ["Authentic Courage", "Emotional Honesty in Prayer", "Owning Mistakes", "Uniting Jerusalem"],
        "story": "Overlooked youngest shepherd who refused King Saul's heavy armor to face Goliath with a sling and faith, united Jerusalem as Israel's capital, and poured every human emotion — joy, grief, gratitude, fear, and awe — into the Book of Psalms (Tehillim). When confronted by the prophet Nathan over his greatest moral failure, David spoke two historic words: 'Chatati — I have sinned.'",
        "sages_say": "The Talmud (Moed Katan 16b) honors David as 'the sweet singer of Israel' and 'the one who raised the banner of Teshuvah' — proving greatness isn't perfection, but radical honesty when you fall.",
        "today": "David's Psalms still comfort millions 3,000 years later because he never faked his feelings. And his instant 'I was wrong' — zero excuses, zero spin — is the rarest superpower in modern leadership and marriage.",
    },
    {
        "slug": "king-solomon",
        "name": "King Solomon (Shlomo)",
        "he_name": "שְׁלֹמֹה הַמֶּלֶךְ",
        "he_meaning": "Peace / Wholeness (Shalom)",
        "archetype": "Wisdom, Discernment & Builder of the First Temple",
        "era": "First Temple Era · I Kings 3–11 · Proverbs · Ecclesiastes",
        "refs": "I Kings 3:5-28; 8:22-43; Proverbs 3:5-18; Ecclesiastes 3:1",
        "art": "/art/solomon-temple.jpg",
        "traits": ["Listening Heart (Lev Shome'a)", "Discernment", "Universal Hospitality", "Builder of Peace"],
        "story": "When God offered young Solomon anything he wished, he didn't ask for wealth, victory, or long life — he asked for a 'Lev Shome'a' (a listening, understanding heart) to judge fairly. He built the First Temple in Jerusalem, dedicating it as a house of prayer even for the distant foreigner who comes seeking God (I Kings 8:41-43), and authored Proverbs' timeless practical wisdom.",
        "sages_say": "Notice Solomon's dedication prayer asks God to answer the stranger from a far land — showing the Temple was envisioned as a beacon of peace for all humanity.",
        "today": "In a noisy world obsessed with talking over one another, Solomon's greatest request — a *listening heart* — is the highest form of wisdom in business, parenting, and community.",
    },
    {
        "slug": "elijah",
        "name": "Elijah the Prophet (Eliyahu)",
        "he_name": "אֵלִיָּהוּ הַנָּבִיא",
        "he_meaning": "My God Is the Lord",
        "archetype": "Fearless Truth-Teller, Healer of Burnout & Messenger of Peace",
        "era": "Prophets · I & II Kings · Malachi 3:23-24",
        "refs": "I Kings 18:19-19:18; Malachi 3:23-24",
        "art": "/art/elijah-horeb.jpg",
        "traits": ["Courage Under Pressure", "Honesty About Burnout", "Listening for the Still Small Voice", "Reconciling Generations"],
        "story": "After confronting idolatry dramatically on Mount Carmel, Elijah collapses in exhaustion under a desert tree. An angel gently feeds him warm bread and lets him rest — and at Sinai he discovers God is not in the roaring wind, earthquake, or fire, but in a 'Kol Demamah Dakah' — a still, small voice. Welcomed at every Passover Seder and Havdalah as herald of peace.",
        "sages_say": "Malachi concludes the Prophets promising Elijah will 'turn the hearts of parents to children, and children to parents' — bridging generational divides.",
        "today": "Even heroes burn out. Elijah's story validates rest, nourishment, and stepping away from loud spectacle and outrage cycles to hear the quiet voice of clarity and compassion.",
    },
    {
        "slug": "esther-mordechai",
        "name": "Queen Esther & Mordechai",
        "he_name": "אֶסְתֵּר הַמַּלְכָּה וּמָרְדְּכַי",
        "he_meaning": "Hidden Star & Steadfast Servant",
        "archetype": "Quiet Courage, Strategic Wisdom & Diaspora Solidarity",
        "era": "Persian Period · Book of Esther (Purim)",
        "refs": "Esther 4:13-16; 9:22",
        "art": "/art/esther-shushan.jpg",
        "traits": ["Rising to the Moment", "Strategic Patience", "Solidarity", "Joy Paired with Tzedakah"],
        "story": "When Haman plots to annihilate the Jewish people across 127 provinces of Persia, Mordechai challenges Esther: 'Who knows if you reached this royal place for just such a moment as this?' Risking her life, Esther uses timing, wisdom, and courage to save her people — establishing Purim with gifts to friends and charity to the poor.",
        "sages_say": "God's Name never appears once in Megillat Esther — teaching 'Hester Panim' (hidden providence): when heaven seems quiet, brave human action becomes the miracle.",
        "today": "You don't need to wait for an obvious miracle to make a difference. Ask Mordechai's timeless question about your own talents, position, and community: 'What if I am right here for just such a moment as this?'",
    },
]

STORY_ENRICHMENT = {
    "01-creation-and-shabbat": {
        "art": "/art/creation-shabbat.jpg",
        "characters": ["Adam & Eve (First Humanity)"],
        "symbols": ["shabbat-candles", "etz-chaim", "sefer-torah"],
        "today_title": "Protecting Your Sanctuary in Time",
        "today_points": [
            "Every person you meet — colleague, stranger, or critic — carries B'tzelem Elohim (inherent infinite dignity).",
            "Unplugging on Shabbat is the world's oldest antidote to digital burnout: stepping off the treadmill to actually *be* with family.",
            "Creation starts with speech ('And God said...'): our words literally build or tear down the worlds around us every day.",
        ],
    },
    "02-noah-and-the-rainbow": {
        "art": "/art/noah-rainbow.jpg",
        "characters": ["Noah & His Family"],
        "symbols": ["rainbow-covenant", "etz-chaim"],
        "today_title": "Integrity When Nobody Else Is Doing It",
        "today_points": [
            "Noah built the Ark for years before a single drop of rain fell — long-term character and preparation often look odd until the storm hits.",
            "The Seven Noahide Laws remind us that fairness, honesty, and compassion to animals are universal human responsibilities.",
            "Tevah means both 'Ark' and 'Word': building a home of calm, respectful words protects your family through life's floods.",
        ],
    },
    "03-abraham-lech-lecha": {
        "art": "/art/abraham-stars.jpg",
        "characters": ["abraham-sarah"],
        "symbols": ["sefer-torah", "mezuzah"],
        "today_title": "Open-Tent Hospitality & Stepping Into Growth",
        "today_points": [
            "Lech Lecha ('Go to yourself'): real self-discovery happens when you leave comfort zones for a higher calling.",
            "Abraham paused a Divine vision to serve three dusty strangers — never get so 'busy' or 'important' that you walk past someone needing kindness.",
            "Like Abraham arguing over Sodom, healthy faith asks hard moral questions and stands up for fairness.",
        ],
    },
    "04-akeidat-yitzchak": {
        "art": "/art/abraham-stars.jpg",
        "characters": ["abraham-sarah", "isaac-rebecca"],
        "symbols": ["shofar"],
        "today_title": "Showing Up with 'Hineni' & Reverence for Life",
        "today_points": [
            "The Akeidah permanently shattered ancient pagan child sacrifice, enshrining the sanctity of human life at the heart of Jewish ethics.",
            "Saying 'Hineni' ('Here I am — fully present') to your spouse, child, or community is the rarest gift in an age of divided attention.",
            "Hearing the Shofar reminds us we can always pivot when heaven calls us to a higher path of mercy.",
        ],
    },
    "05-jacobs-ladder-and-israel": {
        "art": "/art/jacobs-ladder.jpg",
        "characters": ["jacob-rachel-leah"],
        "symbols": ["jacobs-ladder", "mezuzah"],
        "today_title": "Finding Meaning Right Where You Stand",
        "today_points": [
            "Jacob discovered holiness on a hard stone in exile — you don't need perfect circumstances to feel connected to God and purpose.",
            "Being named 'Israel' (one who wrestles and prevails) normalizes honest struggle: wrestling with doubts or hardship makes you stronger, not weaker.",
            "Jacob's reunion with Esau shows it is never too late to take the humble first step toward healing a family rift.",
        ],
    },
    "06-joseph-and-his-brothers": {
        "art": "/art/joseph-egypt.jpg",
        "characters": ["joseph", "jacob-rachel-leah"],
        "symbols": ["etz-chaim"],
        "today_title": "Integrity in the Pit & Forgiveness at the Top",
        "today_points": [
            "Joseph stayed trustworthy in Potiphar's house and in prison — character built in obscurity is what prepares you for opportunity.",
            "Holding power over people who hurt you is the ultimate test: Joseph used his influence to feed and heal rather than settle scores.",
            "Real apology isn't just words; like Judah standing up for Benjamin, it's acting differently when the exact same test returns.",
        ],
    },
    "07-moses-and-the-burning-bush": {
        "art": "/art/burning-bush.jpg",
        "characters": ["moses", "miriam-aaron"],
        "symbols": ["burning-bush", "menorah"],
        "today_title": "Noticing Quiet Wonders & Reluctant Leadership",
        "today_points": [
            "Five brave women launched the Exodus before Moses spoke a word — everyday moral courage often comes from unexpected people.",
            "God waited for Moses to 'turn aside and look': slow down enough to notice the quiet burning bushes of need and beauty around you.",
            "Feeling unqualified ('Who am I?') doesn't disqualify you — humility is actually the prerequisite for trustworthy leadership.",
        ],
    },
    "08-exodus-passover-and-sea": {
        "art": "/art/exodus-sea.jpg",
        "characters": ["moses", "miriam-aaron"],
        "symbols": ["shabbat-candles", "menorah"],
        "today_title": "Empathy Born From Memory & Taking the First Step",
        "today_points": [
            "Nachshon stepped into the sea before it split: clarity often arrives *after* you take the first courageous step, not before.",
            "Spilling drops of wine at the Seder for the plagues teaches mature empathy — never gloat over anyone's suffering.",
            "Freedom isn't just 'nobody tells me what to do' — real freedom is using your liberty for purpose, family, and lifting up the stranger.",
        ],
    },
    "09-mount-sinai-ten-commandments": {
        "art": "/art/sinai-tablets.jpg",
        "characters": ["moses", "miriam-aaron"],
        "symbols": ["luchot", "shofar", "sefer-torah"],
        "today_title": "Why Ethics & Faith Belong on Two Paired Tablets",
        "today_points": [
            "Israel received Torah only when they camped 'like one person with one heart' — unity and mutual respect unlock breakthroughs.",
            "Pairing duties to God with duties to neighbors proves honest business, truthful speech, and honoring parents ARE sacred acts.",
            "Giving Torah in the ownerless desert teaches that wisdom belongs to every curious heart, regardless of background or wealth.",
        ],
    },
    "10-golden-calf-and-mercy": {
        "art": "/art/sinai-tablets.jpg",
        "characters": ["moses", "miriam-aaron"],
        "symbols": ["luchot", "shofar"],
        "today_title": "Keeping the Broken Pieces Beside the Whole",
        "today_points": [
            "Storing the shattered First Tablets right beside the whole Second Tablets teaches that our mistakes and scars don't erase our worth.",
            "The Thirteen Attributes of Mercy ('slow to anger, abounding in kindness') give us a daily blueprint for patience with loved ones and ourselves.",
            "Panic makes us build 'golden calves' (quick fixes and distractions); true stability comes from patient trust and second chances.",
        ],
    },
    "11-twelve-spies-and-courage": {
        "art": "/art/promised-land.jpg",
        "characters": ["joshua-caleb", "moses"],
        "symbols": ["tzitzit", "magen-david"],
        "today_title": "Overcoming the 'Grasshopper Mindset'",
        "today_points": [
            "'We were like grasshoppers in our own eyes, and so we were in theirs' — self-doubt projects outward before anyone else judges you.",
            "Truthful reporting vs. demoralizing negativity: Caleb and Joshua saw the exact same challenges yet spoke with calm possibility.",
            "Guard the energy you bring into your team, synagogue, and family — courage is just as contagious as fear.",
        ],
    },
    "12-shema-and-moses-farewell": {
        "art": "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "characters": ["moses", "joshua-caleb"],
        "symbols": ["mezuzah", "sefer-torah", "etz-chaim"],
        "today_title": "'It Is Not in Heaven' — Living Torah Every Day",
        "today_points": [
            "The Shema starts with 'Listen' — active, whole-hearted listening is the foundation of faith, marriage, and friendship.",
            "'It is not in heaven' empowers every generation to study, ask questions, and apply Jewish ethics thoughtfully to modern realities.",
            "'Choose life!' reminds us every morning that our attitude, kindness, and integrity are active daily choices.",
        ],
    },
    "13-ruth-and-chesed": {
        "art": "/art/ruth-harvest.jpg",
        "characters": ["ruth-boaz"],
        "symbols": ["etz-chaim", "shabbat-candles"],
        "today_title": "Dignified Kindness & Belonging",
        "today_points": [
            "No miracles, no thunder — Ruth shows that quiet loyalty and showing up for a grieving friend reshape history.",
            "Boaz greeted his workers warmly and helped Ruth without embarrassing her — model dignified leadership and discreet tzedakah.",
            "Welcoming newcomers with warmth (as Bethlehem welcomed Ruth) strengthens the entire synagogue for generations.",
        ],
    },
    "14-david-and-goliath": {
        "art": "/art/david-harp.jpg",
        "characters": ["king-david"],
        "symbols": ["magen-david", "shofar"],
        "today_title": "Take Off Someone Else's Armor",
        "today_points": [
            "David won only after taking OFF King Saul's oversized armor — don't imitate someone else's style; bring your authentic strengths.",
            "'Humans see outward appearances, God sees the heart' — resist social-media comparison and invest in quiet inner character.",
            "Faithfulness in small unseen tasks (tending sheep) builds the quiet mastery needed when your big moment arrives.",
        ],
    },
    "15-elijah-still-small-voice": {
        "art": "/art/elijah-horeb.jpg",
        "characters": ["elijah"],
        "symbols": ["menorah", "shabbat-candles"],
        "today_title": "Healing Burnout & Hearing the Still Small Voice",
        "today_points": [
            "Before giving Elijah a mission, the angel gave him bread, water, and sleep — caring for your body and rest IS spiritual work.",
            "God wasn't in the loud wind, earthquake, or fire: step back from noisy outrage feeds to hear your own still, small voice of clarity.",
            "Passing the mantle to Elisha shows that sustainable impact comes through mentoring the next generation, not carrying everything alone.",
        ],
    },
    "16-esther-jonah-daniel": {
        "art": "/art/esther-shushan.jpg",
        "characters": ["esther-mordechai", "king-solomon"],
        "symbols": ["sefer-torah", "magen-david", "menorah"],
        "today_title": "Rising to 'Such a Time as This'",
        "today_points": [
            "Esther teaches hidden providence: when you don't see obvious miracles, *your* courage and solidarity ARE the miracle.",
            "Jonah reminds us that compassion extends beyond our own circle — nobody is beyond repair and Teshuvah.",
            "Daniel models proud Jewish identity paired with excellence, integrity, and respectful citizenship in the wider world (just like Brussels' European Quarter!).",
        ],
    },
}


def list_symbols() -> list:
    return SYMBOLS


def list_characters() -> list:
    return CHARACTERS


TORAH_TIMELINE = [
    {
        "id": "creation",
        "num": "01",
        "era": "Creation & Shabbat",
        "he_era": "בְּרֵאשִׁית וְשַׁבָּת",
        "dates": "Dawn of History · Genesis 1–11",
        "emoji": "🌅",
        "art": "/art/creation-shabbat.jpg",
        "books": "Genesis 1–11",
        "figures": ["Adam & Eve", "Noah"],
        "story_slug": "01-creation-and-shabbat",
        "summary": "Light emerges out of darkness in six days of Creation, crowned by the world's first sanctuary in time — Shabbat — followed by Noah's Ark and the universal Rainbow Covenant of peace.",
        "today": "Every human being carries B'tzelem Elohim (infinite dignity), and Shabbat remains humanity's weekly antidote to burnout.",
    },
    {
        "id": "patriarchs",
        "num": "02",
        "era": "Patriarchs & Matriarchs",
        "he_era": "הָאָבוֹת וְהָאִמָּהוֹת",
        "dates": "c. 1800 – 1600 BCE · Genesis 12–50",
        "emoji": "⛺",
        "art": "/art/abraham-stars.jpg",
        "books": "Genesis 12–50",
        "figures": ["Abraham & Sarah", "Isaac & Rebecca", "Jacob, Rachel & Leah", "Joseph"],
        "story_slug": "05-jacobs-ladder-and-israel",
        "summary": "From Abraham & Sarah's open-tent hospitality to Jacob's Ladder and wrestling until dawn as 'Israel', and Joseph's integrity and forgiveness in Egypt — the Twelve Tribes are born.",
        "today": "Judaism starts in a family tent, not an imperial palace — showing that hospitality, honest struggle, and forgiveness build civilizations.",
    },
    {
        "id": "exodus-sinai",
        "num": "03",
        "era": "Exodus & Mount Sinai",
        "he_era": "יְצִיאַת מִצְרַיִם וּמַתַּן תּוֹרָה",
        "dates": "c. 1313 BCE · Exodus – Deuteronomy",
        "emoji": "🔥",
        "art": "/art/sinai-tablets.jpg",
        "books": "Exodus, Leviticus, Numbers, Deuteronomy",
        "figures": ["Moses", "Miriam", "Aaron", "Jethro"],
        "story_slug": "09-mount-sinai-ten-commandments",
        "summary": "Five brave women launch the liberation from Egyptian slavery, the Sea of Reeds splits as Miriam sings, and Israel stands 'as one heart' at Sinai to receive the Paired Tablets of Torah.",
        "today": "Remembering slavery turns memory into empathy: 'Love the stranger, for you were strangers in Egypt' (36 times in Torah!).",
    },
    {
        "id": "entry-judges",
        "num": "04",
        "era": "Promised Land & Judges",
        "he_era": "יְהוֹשֻׁעַ, שׁוֹפְטִים וְרוּת",
        "dates": "c. 1273 – 1025 BCE · Joshua, Judges, Ruth",
        "emoji": "🍇",
        "art": "/art/promised-land.jpg",
        "books": "Joshua, Judges, Book of Ruth",
        "figures": ["Joshua & Caleb", "Deborah", "Ruth & Boaz", "Samuel"],
        "story_slug": "13-ruth-and-chesed",
        "summary": "Joshua & Caleb lead Israel into the Land of milk, honey, vineyards and pomegranates; courageous leaders like Deborah and quiet acts of Chesed by Ruth & Boaz shape Israel's soul.",
        "today": "Quiet everyday kindness (Ruth) and resisting herd panic (Caleb) matter just as much as headline victories.",
    },
    {
        "id": "kings-temple",
        "num": "05",
        "era": "David, Solomon & First Temple",
        "he_era": "מַלְכוּת בֵּית דָּוִד וּבֵית רִאשׁוֹן",
        "dates": "c. 1000 – 930 BCE · Samuel, Kings, Psalms, Proverbs",
        "emoji": "🏛",
        "art": "/art/solomon-temple.jpg",
        "books": "I–II Samuel, I Kings, Psalms, Proverbs",
        "figures": ["King David", "King Solomon"],
        "story_slug": "14-david-and-goliath",
        "summary": "David unites Jerusalem and pours every human emotion into the Book of Psalms; Solomon asks for a 'listening heart' and builds the First Temple with Menorah windows shining light outward.",
        "today": "True leadership pairs authentic honesty (David) with a listening heart and outward-shining warmth (Solomon).",
    },
    {
        "id": "prophets",
        "num": "06",
        "era": "Age of the Prophets",
        "he_era": "תְּקוּפַת הַנְּבִיאִים",
        "dates": "c. 870 – 550 BCE · Kings, Isaiah, Jeremiah, Jonah",
        "emoji": "⛰",
        "art": "/art/elijah-horeb.jpg",
        "books": "Elijah, Isaiah, Jeremiah, Ezekiel, Jonah, Hosea",
        "figures": ["Elijah", "Isaiah", "Jeremiah", "Jonah"],
        "story_slug": "15-elijah-still-small-voice",
        "summary": "Prophets speak fearless moral truth to kings — Elijah hears God in the 'still, small voice' on Horeb, Isaiah envisions swords beaten into plowshares, and Jonah learns universal mercy.",
        "today": "Step back from noisy spectacle to hear the quiet voice of conscience, justice, and compassion.",
    },
    {
        "id": "second-temple",
        "num": "07",
        "era": "Purim, Return & Second Temple",
        "he_era": "שִׁיבַת צִיּוֹן וּבֵית שֵׁנִי",
        "dates": "538 BCE – 70 CE · Esther, Ezra, Nehemiah, Chanukah",
        "emoji": "👑",
        "art": "/art/esther-shushan.jpg",
        "books": "Esther, Daniel, Ezra, Nehemiah",
        "figures": ["Queen Esther & Mordechai", "Ezra the Scribe", "Maccabees"],
        "story_slug": "16-esther-jonah-daniel",
        "summary": "Esther & Mordechai save Persian Jewry 'for such a time as this'; Ezra restores public Torah reading in Jerusalem; the Maccabees rededicate the Menorah (Chanukah); Dead Sea Scrolls preserve Tanakh verbatim.",
        "today": "Hidden providence works through brave human action — and one small jar of pure light outlasts empires.",
    },
    {
        "id": "sages-talmud",
        "num": "08",
        "era": "Mishnah, Talmud & Pirkei Avot",
        "he_era": "חֲזַ״ל · מִשְׁנָה וְתַלְמוּד",
        "dates": "70 – 500 CE · Ethics of the Fathers & Babylonian Talmud",
        "emoji": "📜",
        "art": "/art/jerusalem-scroll.jpg",
        "books": "Mishnah, Pirkei Avot, Talmud, Midrash Rabbah",
        "figures": ["Hillel & Shammai", "Rabbi Akiva", "Rabbi Yehudah HaNasi"],
        "story_slug": "12-shema-and-moses-farewell",
        "summary": "After the Temple falls, the Sages build a portable homeland of study, debate, and kindness — preserving lively disagreement 'for the sake of Heaven' and Pirkei Avot's timeless ethics.",
        "today": "Healthy disagreement with deep mutual respect (Hillel & Shammai) is how wisdom stays alive across centuries.",
    },
    {
        "id": "commentators",
        "num": "09",
        "era": "Great Classical Commentators",
        "he_era": "רַשִׁ״י, רַמְבַּ״ן, אוֹר הַחַיִּים",
        "dates": "1040 – 1750 CE · France, Spain, North Africa, Jerusalem",
        "emoji": "🕯",
        "art": "/art/sacred-symbols.jpg",
        "books": "Rashi, Rambam, Ramban, Ibn Ezra, Sforno, Or HaChaim",
        "figures": ["Rashi (Troyes)", "Maimonides", "Ramban", "Or HaChaim"],
        "story_slug": "03-abraham-lech-lecha",
        "summary": "Masters across Troyes, Cordoba, Girona, Italy, and Morocco illuminate every verse through PaRDeS — weaving plain meaning, law, philosophy, and mystical light directly into our local library.",
        "today": "Every single one of these voices sits right inside this offline Sanctuary — ready to teach in seconds!",
    },
    {
        "id": "today-5787",
        "num": "10",
        "era": "Living Synagogue Today",
        "he_era": "בֵּית הַכְּנֶסֶת הַיּוֹם · תשפ״ז",
        "dates": "Year 5787 · Brussels & Worldwide",
        "emoji": "✡",
        "art": "/art/jacobs-ladder.jpg",
        "books": "54 Weekly Parashiyot Read Worldwide in Sync",
        "figures": ["Rabbi Michoel & The European Synagogue", "Every Learner Walking Through the Door"],
        "story_slug": "05-jacobs-ladder-and-israel",
        "summary": "From Rue Froissart 109 in Brussels to Jerusalem and every corner of the globe, synagogues open the exact same Torah scroll each Shabbat — linking 3,300 years of covenant directly to our lives today.",
        "today": "You are not merely reading ancient history — you are the newest living chapter of the Torah timeline!",
    },
]


def list_timeline() -> list:
    return TORAH_TIMELINE


def list_quizzes() -> list:
    return QUIZ_CARDS


def get_story_enrichment(slug: str) -> dict:
    en = STORY_ENRICHMENT.get(slug)
    if not en:
        return {
            "art": "/art/sacred-symbols.jpg",
            "characters": [],
            "symbols": ["sefer-torah", "menorah"],
            "today_title": "Living Torah Today",
            "today_points": [
                "Torah wisdom speaks directly into modern ethics, family life, integrity, and community.",
            ],
        }
    char_map = {c["slug"]: c for c in CHARACTERS}
    sym_map = {s["slug"]: s for s in SYMBOLS}
    chars = []
    for c_ref in en.get("characters", []):
        if c_ref in char_map:
            c = char_map[c_ref]
            chars.append({"slug": c["slug"], "name": c["name"], "he_name": c["he_name"], "archetype": c["archetype"], "today": c["today"], "art": c["art"]})
        else:
            chars.append({"slug": "", "name": c_ref, "he_name": "", "archetype": "Central Figure", "today": "", "art": en["art"]})
    syms = [sym_map[s] for s in en.get("symbols", []) if s in sym_map]
    return {
        "art": en["art"],
        "characters": chars,
        "symbols": syms,
        "today_title": en["today_title"],
        "today_points": en["today_points"],
    }


def build_presentation(kind: str = "story", slug: str = "") -> dict:
    """
    Build a polished, 7-slide full-screen Synagogue / Rabbi Presentation Deck for:
    - kind='story'     (any of the 16 Torah & Tanakh stories)
    - kind='parasha'   (this week's live Parashat Hashavua & Today's Aliyah!)
    - kind='character' (any of the 12 Main Torah Characters)
    """
    if kind == "parasha":
        daily = torah_db.get_daily_portion()
        p = daily["parasha"]
        ms = daily.get("matching_story")
        p_slug = (p.get("slug") or p.get("en_name") or "").lower()
        story_key = ms["slug"] if ms else "05-jacobs-ladder-and-israel"
        if "vayishlach" in p_slug or "vayetzei" in p_slug:
            story_key = "05-jacobs-ladder-and-israel"
        en = get_story_enrichment(story_key)
        # Grab top 3 verses + commentaries from today's Aliyah
        v_slides = [s for s in daily.get("slides", []) if s.get("kind") == "verse"]
        anchor_v = v_slides[0] if v_slides else {}
        comm_items = []
        for vs in v_slides[:8]:
            if vs.get("commentary"):
                comm_items.append({"author": vs.get("commentator", "Rashi"), "ref": vs.get("ref", ""), "text": vs.get("commentary", "")})
            if len(comm_items) >= 3:
                break
        return {
            "deck_title": f"Parashat {p['en_name']} — {daily['day_en']} Presentation",
            "he_title": f"פרשת {p['he_name']}",
            "subtitle": f"{daily['aliyah_en']} ({daily['aliyah_ref']}) · The European Synagogue (theshul.eu)",
            "art": en["art"],
            "slides": [
                {
                    "type": "title",
                    "kicker": f"Weekly Torah Presentation · {daily['date_str']}",
                    "title": f"Parashat {p['en_name']}",
                    "he_title": f"פרשת {p['he_name']}",
                    "subtitle": f"Today's Reading ({daily['day_en']} · {daily['aliyah_en']}): {daily['aliyah_ref']}  |  Haftarah: {p['haftarah']}",
                    "art": en["art"],
                    "narration": f"Shalom and welcome to our Torah presentation on Parashat {p['en_name']}. Today we focus on {daily['aliyah_en']}, {daily['aliyah_ref']}. {p['summary']}",
                },
                {
                    "type": "story",
                    "kicker": "1 · The Living Narrative & Key Verse",
                    "title": anchor_v.get("ref") or p["ref"],
                    "he_text": anchor_v.get("he_text", ""),
                    "body": p["summary"] + ("\n\n" + anchor_v.get("en_text", "") if anchor_v.get("en_text") else ""),
                    "art": en["art"],
                    "narration": f"The heart of Parashat {p['en_name']}: {p['summary']}",
                },
                {
                    "type": "characters",
                    "kicker": "2 · Main Characters & Human Depth",
                    "title": "Who We Meet in This Portion",
                    "characters": en["characters"] or CHARACTERS[:2],
                    "narration": "Every Torah portion is a mirror of real human character, courage, and growth.",
                },
                {
                    "type": "symbols",
                    "kicker": "3 · Sacred Symbols & Imagery",
                    "title": "Symbols Hidden Inside the Story",
                    "symbols": en["symbols"],
                    "narration": "Look closely at the sacred symbols woven into this week's reading.",
                },
                {
                    "type": "commentators",
                    "kicker": "4 · Classical Commentators (PaRDeS)",
                    "title": "What Rashi, Ramban & the Sages Teach",
                    "items": comm_items or [{"author": "Classical Tradition", "ref": p["ref"], "text": p["summary"]}],
                    "narration": " ".join(f"{c['author']} teaches: {c['text'][:180]}" for c in comm_items[:2]) or p["summary"],
                },
                {
                    "type": "today",
                    "kicker": "5 · Applying It in Today's Terms",
                    "title": en["today_title"],
                    "points": en["today_points"],
                    "art": en["art"],
                    "narration": f"Applying this in today's terms — {en['today_title']}. " + " ".join(en["today_points"]),
                },
                {
                    "type": "discussion",
                    "kicker": "6 · Synagogue & Shabbat Table Discussion",
                    "title": "Questions for Rabbi Michoel's Community",
                    "questions": [
                        f"Where do you see yourself in today's reading of Parashat {p['en_name']}?",
                        "Which character's choice speaks most honestly to a decision you face this week?",
                        "How can we bring one concrete teaching from this Parashah into our home and community?",
                    ],
                    "narration": f"To close our presentation on Parashat {p['en_name']}, consider: how can we bring one living lesson from this portion into our week?",
                },
            ],
        }

    if kind == "character":
        char = next((c for c in CHARACTERS if c["slug"] == slug), CHARACTERS[0])
        return {
            "deck_title": f"{char['name']} — Character Portrait",
            "he_title": char["he_name"],
            "subtitle": f"{char['archetype']} · {char['refs']}",
            "art": char["art"],
            "slides": [
                {
                    "type": "title",
                    "kicker": f"Torah Character Study · {char['era']}",
                    "title": char["name"],
                    "he_title": char["he_name"],
                    "subtitle": f"Name Meaning: {char['he_meaning']}  ·  {char['archetype']}",
                    "art": char["art"],
                    "narration": f"Character portrait: {char['name']}, whose Hebrew name means {char['he_meaning']}. {char['archetype']}.",
                },
                {
                    "type": "story",
                    "kicker": "1 · Life & Turning Points",
                    "title": f"The Journey of {char['name']}",
                    "he_text": char["he_name"],
                    "body": char["story"],
                    "traits": char["traits"],
                    "art": char["art"],
                    "narration": char["story"],
                },
                {
                    "type": "commentators",
                    "kicker": "2 · Through the Eyes of the Sages",
                    "title": "Rashi, Midrash & Talmud Insights",
                    "items": [{"author": "Classical Sages", "ref": char["refs"], "text": char["sages_say"]}],
                    "narration": char["sages_say"],
                },
                {
                    "type": "today",
                    "kicker": "3 · Applying It in Today's Terms",
                    "title": f"What {char['name']} Teaches Us Today",
                    "points": [char["today"]] + [f"Core Strength to Practice: {t}" for t in char["traits"][:3]],
                    "art": char["art"],
                    "narration": f"In today's terms: {char['today']}",
                },
                {
                    "type": "discussion",
                    "kicker": "4 · Reflection & Community Discussion",
                    "title": "Bringing This Character Into Our Week",
                    "questions": [
                        f"Which trait of {char['name']} ({', '.join(char['traits'][:2])}) feels hardest to practice in modern life?",
                        f"If {char['name']} walked into Brussels today, what would they notice first?",
                        "Who in our own family or synagogue reminds you of this strength?",
                    ],
                    "narration": f"As we reflect on {char['name']}, which of their strengths can we practice this week?",
                },
            ],
        }

    # Default: Story presentation (any of the 16 curated stories!)
    doc = torah_db.get_document(slug) if slug else None
    if not doc:
        docs = torah_db.list_documents("story")
        doc = docs[0] if docs else {}
    en = get_story_enrichment(doc.get("slug", ""))
    verses = torah_db.lookup_verses(doc.get("refs", ""), max_verses=3)
    anchor_v = verses[0] if verses else {}

    # Parse commentary bullets & discussion questions cleanly
    comm_lines = [l.lstrip("-• ").strip() for l in (doc.get("commentators_note") or "").splitlines() if l.strip()]
    comm_items = []
    for cl in comm_lines[:4]:
        if ":" in cl:
            au, tx = cl.split(":", 1)
            comm_items.append({"author": au.replace("**", "").strip(), "ref": doc.get("refs", ""), "text": tx.replace("**", "").strip()})
        else:
            comm_items.append({"author": "Classical Tradition", "ref": doc.get("refs", ""), "text": cl.replace("**", "")})
    disc_lines = [re.sub(r"^\d+\.\s*", "", l).strip() for l in (doc.get("discussion_questions") or "").splitlines() if l.strip()]

    return {
        "deck_title": doc.get("title", "Torah Presentation"),
        "he_title": doc.get("he_title", ""),
        "subtitle": f"{doc.get('subtitle', '')} · {doc.get('refs', '')}",
        "art": en["art"],
        "slides": [
            {
                "type": "title",
                "kicker": f"Torah Story Presentation · {doc.get('refs', '')}",
                "title": doc.get("title", ""),
                "he_title": doc.get("he_title", ""),
                "subtitle": doc.get("subtitle", ""),
                "art": en["art"],
                "narration": f"Welcome to our presentation on {doc.get('title', '')}. {doc.get('subtitle', '')}.",
            },
            {
                "type": "story",
                "kicker": "1 · The Story",
                "title": doc.get("title", ""),
                "he_text": anchor_v.get("he_text", ""),
                "body": doc.get("kid_story", "") or doc.get("body_md", "")[:900],
                "art": en["art"],
                "narration": doc.get("kid_story", "")[:900],
            },
            {
                "type": "characters",
                "kicker": "2 · Main Characters",
                "title": "Meet the Voices in This Story",
                "characters": en["characters"],
                "narration": "Let's meet the main characters whose choices shape this timeless story.",
            },
            {
                "type": "symbols",
                "kicker": "3 · Sacred Symbols & Imagery",
                "title": "Symbols That Unlock the Meaning",
                "symbols": en["symbols"],
                "narration": "Every detail in the Torah carries enduring symbolic meaning.",
            },
            {
                "type": "commentators",
                "kicker": "4 · Classical Commentators & PaRDeS",
                "title": "Rashi, Ramban, Ibn Ezra & Midrash",
                "items": comm_items,
                "pardes": doc.get("adult_analysis", ""),
                "narration": " ".join(f"{c['author']}: {c['text'][:170]}" for c in comm_items[:2]),
            },
            {
                "type": "today",
                "kicker": "5 · Applying It in Today's Terms",
                "title": en["today_title"],
                "points": en["today_points"],
                "art": en["art"],
                "narration": f"Applying this in today's terms: {en['today_title']}. " + " ".join(en["today_points"]),
            },
            {
                "type": "discussion",
                "kicker": "6 · Shabbat Table & Synagogue Discussion",
                "title": "Conversation Starters",
                "questions": disc_lines or ["What lesson from this story resonates most with your life this week?"],
                "narration": "Questions for reflection together: " + " ".join(disc_lines[:2]),
            },
        ],
    }


# =============================================================================
# HANDS-FREE LIVING SHOW ENGINE: GUESS-BEFORE-REVEAL QUIZZES, ANIMATED
# CHARACTER INTERACTION SCENES & TIMELY POP-UP INSIGHTS (ZERO MOUSE REQUIRED!)
# =============================================================================

QUIZ_CARDS = [
    {
        "id": "vayetzei-galed",
        "parashot": ["vayetzei"],
        "badge": "Parashat Vayetzei Challenge",
        "question": "When Jacob & Laban built a stone heap as a peace witness, Laban named it 'Yegar-Sahaduta' while Jacob named it 'Gal-ed'. Why the two names?",
        "options": [
            "Laban spoke Aramaic while Jacob preserved the Hebrew tongue",
            "They were naming two different mountains on opposite borders",
            "Jacob named it after his grandfather Abraham's birthplace",
        ],
        "correct_idx": 0,
        "reveal_fact": "Both mean 'Heap of Witness' (Genesis 31:47)! Even after 20 years living in Laban's Aramaic-speaking household, Jacob kept Hebrew alive — showing how heritage endures in exile.",
        "source_ref": "Genesis 31:47 · Rashi",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "id": "vayetzei-ladder",
        "parashot": ["vayetzei"],
        "badge": "Parashat Vayetzei Riddle",
        "question": "In Jacob's dream at Beit El, what surprising order did the angels move on the ladder?",
        "options": [
            "They flew down from heaven first, then walked up",
            "They ascended UP from earth first, and only then descended",
            "They stood completely still guarding the stone pillow",
        ],
        "correct_idx": 1,
        "reveal_fact": "Genesis 28:12 says 'ascending and descending' (עֹלִים וְיֹרְדִים)! Rashi explains: the angels who guarded Jacob inside the Land of Israel ascended home, while the angels of outside-Israel came down to escort him!",
        "source_ref": "Genesis 28:12 · Rashi",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "id": "vayetzei-years",
        "parashot": ["vayetzei"],
        "badge": "Torah Detail Check",
        "question": "How many years in total did Jacob live and work in Laban's house before returning home?",
        "options": [
            "7 years — one for each day of Creation",
            "14 years — seven for Rachel and seven for Leah",
            "20 years — 14 for his wives and 6 for his flocks",
        ],
        "correct_idx": 2,
        "reveal_fact": "20 years (Genesis 31:38–41)! Fourteen years for Rachel and Leah, plus six more years tending the flocks — and Jacob testifies he never once let a single animal go missing through negligence.",
        "source_ref": "Genesis 31:38–41",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "id": "mezuzah-slant",
        "parashot": ["vaetchanan", "eikev", "vayetzei"],
        "badge": "Sacred Symbol Mystery",
        "question": "Why is a Jewish Mezuzah mounted diagonally (slanted) on the doorpost instead of straight up or flat?",
        "options": [
            "To fit narrow ancient stone doorways in Jerusalem",
            "A loving compromise between Rashi (vertical) and his grandson Rabbeinu Tam (horizontal)",
            "To point directly toward the sunrise every morning",
        ],
        "correct_idx": 1,
        "reveal_fact": "Rashi ruled a Mezuzah should stand vertical; his grandson Rabbeinu Tam ruled horizontal. Jewish tradition slanted it diagonally to honor both — teaching that peace inside a home outweighs winning an argument!",
        "source_ref": "Shulchan Aruch YD 289 · Deuteronomy 6:9",
        "art": "/art/jerusalem-scroll.jpg",
    },
    {
        "id": "menorah-windows",
        "parashot": ["terumah", "tetzaveh", "behaalotecha"],
        "badge": "Temple Architecture Secret",
        "question": "Why were the windows of King Solomon's Temple carved narrow on the INSIDE and wide on the OUTSIDE?",
        "options": [
            "To shine the Menorah's light OUTWARD into the world",
            "To keep Jerusalem winter rain from entering the Sanctuary",
            "So trumpets could echo louder during festivals",
        ],
        "correct_idx": 0,
        "reveal_fact": "Ordinary houses make windows wide inside to let light IN. The Talmud (Menachot 86b) explains the Temple did the reverse: God needs no light — the Menorah exists to radiate warmth and wisdom OUT into the world!",
        "source_ref": "Talmud Menachot 86b · I Kings 6:4",
        "art": "/art/solomon-temple.jpg",
    },
    {
        "id": "burning-bush-humble",
        "parashot": ["shemot"],
        "badge": "Midrash Riddle",
        "question": "Why did God reveal Himself to Moses inside a humble thorny bush (Sneh) rather than a tall cedar tree?",
        "options": [
            "There were no cedar trees growing in Egypt",
            "To show God shares in humanity's pain and chooses humble leadership",
            "Because thorn bushes burn brighter in desert wind",
        ],
        "correct_idx": 1,
        "reveal_fact": "Midrash Shemot Rabbah (2:5) teaches: 'I am with them in distress' (Psalm 91:15). God chose the lowliest bush to teach Moses that true greatness stands shoulder-to-shoulder with the suffering.",
        "source_ref": "Exodus 3:2 · Shemot Rabbah 2:5",
        "art": "/art/burning-bush.jpg",
    },
    {
        "id": "israel-meaning",
        "parashot": ["vayishlach", "vayetzei"],
        "badge": "Hebrew Name Secret",
        "question": "What does the Hebrew name 'Yisrael' (Israel), given to Jacob after his night-long struggle, literally mean?",
        "options": [
            "One who never experiences doubt or hardship",
            "One who wrestles with God and people, and prevails",
            "Dweller of the sunlit mountains",
        ],
        "correct_idx": 1,
        "reveal_fact": "Genesis 32:29 — 'Yisrael' celebrates honest, courageous struggle! Judaism never asks you to pretend life is easy; wrestling with hard questions and holding on until dawn is how strength is forged.",
        "source_ref": "Genesis 32:29",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "id": "noah-rainbow",
        "parashot": ["noach"],
        "badge": "Ramban Insight",
        "question": "In Hebrew, 'Keshet' means both 'rainbow' and 'archer's bow'. Why does the rainbow curve UPWARD away from earth?",
        "options": [
            "Like a warrior hanging up a weapon pointing away in lasting peace",
            "Because clouds only form in half-circles over mountains",
            "To match the rounded roof of Noah's Ark",
        ],
        "correct_idx": 0,
        "reveal_fact": "Ramban on Genesis 9:12 notes a hunter points a bow downward to shoot, but God turned the bow upward — laying down judgment forever as a covenant of mercy with all living creatures.",
        "source_ref": "Genesis 9:12–16 · Ramban",
        "art": "/art/noah-rainbow.jpg",
    },
    {
        "id": "ruth-shavuot",
        "parashot": ["bamidbar"],
        "badge": "Festival Connection",
        "question": "Why do Jewish communities read the Book of Ruth specifically on Shavuot — the holiday of Receiving the Torah?",
        "options": [
            "Ruth's story happens during the barley harvest and shows Torah's heart is Chesed (loving-kindness)",
            "Ruth was Moses's younger sister who carried the tablets",
            "Ruth wrote the Book of Psalms in Jerusalem",
        ],
        "correct_idx": 0,
        "reveal_fact": "The Sages note the Book of Ruth contains no laws of ritual purity — it was written solely to teach the immense reward of kindness (Chesed), and Ruth became the great-grandmother of King David!",
        "source_ref": "Ruth 1:16 · Ruth Rabbah 2:14",
        "art": "/art/ruth-harvest.jpg",
    },
    {
        "id": "tzitzit-613",
        "parashot": ["shelach"],
        "badge": "Hebrew Gematria Surprise",
        "question": "How do the fringes of a Tallit (Tzitzit) numerically encode all 613 Mitzvot of the Torah?",
        "options": [
            "There are 613 tiny threads woven into every corner",
            "The Hebrew word Tzitzit (600) + 8 strings + 5 knots = 613!",
            "The Tallit is exactly 613 centimeters wide",
        ],
        "correct_idx": 1,
        "reveal_fact": "Rashi on Numbers 15:39 shows: Tzitzit (צִיצִת) has gematria 600, plus 8 hanging strings and 5 double knots on each corner = 613 — a visual compass for your values right in front of your eyes!",
        "source_ref": "Numbers 15:39 · Rashi",
        "art": "/art/sinai-tablets.jpg",
    },
    {
        "id": "abraham-tent",
        "parashot": ["vayera", "lech-lecha"],
        "badge": "Hospitality Wisdom",
        "question": "According to the Midrash, what made Abraham & Sarah's desert tent architecture completely unique?",
        "options": [
            "It had four open doorways facing North, South, East & West",
            "It was woven entirely out of silver thread",
            "It floated on a raft along the Euphrates river",
        ],
        "correct_idx": 0,
        "reveal_fact": "Four wide-open entrances — so no weary traveler arriving from any direction ever had to walk around looking for a door! Hospitality (Hachnasat Orchim) welcomes people before they even ask.",
        "source_ref": "Genesis 18:1 · Bereishit Rabbah 48:9",
        "art": "/art/abraham-stars.jpg",
    },
    {
        "id": "sefer-torah-letter",
        "parashot": ["vayeilech", "bereishit"],
        "badge": "Community Secret",
        "question": "If just ONE single Hebrew letter out of 304,805 in a Sefer Torah is cracked or missing, what happens to the scroll?",
        "options": [
            "Only that one chapter is skipped on Shabbat",
            "The entire scroll cannot be used for public reading until that one letter is lovingly repaired",
            "Nothing — one letter out of 304,805 doesn't matter",
        ],
        "correct_idx": 1,
        "reveal_fact": "The Talmud (Menachot 30a) teaches every single letter is indispensable — just like every single person in a synagogue community. Take one person away, and the whole scroll is incomplete!",
        "source_ref": "Talmud Menachot 30a",
        "art": "/art/sacred-symbols.jpg",
    },
    {
        "id": "guess-char-rachel",
        "parashot": ["vayetzei"],
        "badge": "🕵️ Guess the Character!",
        "question": "I was a shepherdess at a well in Haran, shared my secret wedding signs with my sister so she wouldn't be embarrassed, and my tears move Heaven. Who am I?",
        "options": [
            "Miriam the Prophetess",
            "Rachel Imeinu (Matriarch Rachel)",
            "Queen Esther of Shushan",
        ],
        "correct_idx": 1,
        "reveal_fact": "Rachel Imeinu (Genesis 29)! The Midrash (Eichah Rabbah) teaches that Rachel's quiet act of self-sacrifice for Leah is why God promised: 'Restrain your voice from weeping — your children shall return to their borders!' (Jeremiah 31:16).",
        "source_ref": "Genesis 29:9–25 · Jeremiah 31:15–16",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "id": "true-myth-shabbat",
        "parashot": ["bereishit", "yitro", "vayetzei"],
        "badge": "⚡ True or Myth?",
        "question": "TRUE OR MYTH: In the Torah, the very FIRST thing God calls 'Holy' (Kadosh) is not a mountain or a temple — it is a day in time (Shabbat)!",
        "options": [
            "TRUE — Genesis 2:3 sanctifies the Seventh Day before any place on earth!",
            "MYTH — Mount Sinai was called holy first",
            "MYTH — Jerusalem was named holy in Genesis 1",
        ],
        "correct_idx": 0,
        "reveal_fact": "100% TRUE! Rabbi Abraham Joshua Heschel famously called Shabbat 'a Cathedral in Time.' Anyone can carry holiness into their week — wherever they live on earth!",
        "source_ref": "Genesis 2:3",
        "art": "/art/creation-shabbat.jpg",
    },
    {
        "id": "torah-numbers-tribes",
        "parashot": ["vayetzei", "vayishlach"],
        "badge": "🔢 Torah by the Numbers",
        "question": "Jacob had 12 sons who became the 12 Tribes of Israel. How many of them were born in THIS week's Parashah (Vayetzei) alone?",
        "options": [
            "Only 3 sons (Reuben, Shimon, and Levi)",
            "11 of the 12 sons! Only Benjamin was born later in the Land of Israel",
            "All 12 sons were born in Egypt",
        ],
        "correct_idx": 1,
        "reveal_fact": "Eleven of the twelve tribes — from Reuben all the way to Joseph — are born right inside Parashat Vayetzei (Genesis 29–30)! Only Benjamin is born later on the road to Bethlehem.",
        "source_ref": "Genesis 29:31–30:24",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "id": "guess-char-joseph",
        "parashot": ["vayeshev", "miketz", "vayetzei"],
        "badge": "🕵️ Guess the Character!",
        "question": "Sold into slavery at 17, falsely imprisoned in Egypt, yet I interpreted Pharaoh's dreams and saved the entire region from famine without taking revenge. Who am I?",
        "options": [
            "Joseph (Yosef HaTzaddik)",
            "Joshua son of Nun",
            "King Solomon",
        ],
        "correct_idx": 0,
        "reveal_fact": "Joseph (Genesis 37–50)! When his brothers feared revenge, Joseph told them: 'You meant it for harm, yet God wove it for good — to keep many people alive.' True strength forgives.",
        "source_ref": "Genesis 50:20",
        "art": "/art/joseph-egypt.jpg",
    },
    {
        "id": "shul-secret-shofar",
        "parashot": ["vayera", "emor"],
        "badge": "🕍 Synagogue Sound Mystery",
        "question": "Why must a Rosh Hashanah Shofar be naturally curved (like a ram's horn) rather than straightened out?",
        "options": [
            "Curved horns are louder in large courtyards",
            "It symbolizes bending our hearts in humility and sincere reflection before God",
            "Straight horns only existed in Babylon",
        ],
        "correct_idx": 1,
        "reveal_fact": "The Talmud (Rosh Hashanah 26b) explains: the more a person bends their ego in honesty and humility, the higher their prayer rises!",
        "source_ref": "Talmud Rosh Hashanah 26b",
        "art": "/art/sacred-symbols.jpg",
    },
    {
        "id": "true-myth-elijah",
        "parashot": ["pinchas", "vayetzei"],
        "badge": "⚡ True or Myth?",
        "question": "When Prophet Elijah waited on Mount Horeb for God's voice, where did God speak — in the wind, the earthquake, the fire, or a 'still, small voice'?",
        "options": [
            "Inside the roaring fire that split the rocks",
            "In the 'Kol Demamah Dakah' — a still, gentle whisper after the storm",
            "Through a great thunderbolt from the sea",
        ],
        "correct_idx": 1,
        "reveal_fact": "I Kings 19:11–12: God was NOT in the wind, earthquake, or fire — God was in the 'still, small voice' (קוֹל דְּמָמָה דַקָּה). The loudest noise in life is rarely the wisest.",
        "source_ref": "I Kings 19:11–12",
        "art": "/art/elijah-horeb.jpg",
    },
    {
        "id": "guess-char-esther",
        "parashot": ["tetzaveh", "vayetzei"],
        "badge": "🕵️ Guess the Character!",
        "question": "My Hebrew name 'Hadassah' means myrtle tree, my Persian name means 'hidden star', and my uncle asked: 'Who knows if you reached this moment for such a time as this?'",
        "options": [
            "Deborah the Judge",
            "Queen Esther",
            "Hannah mother of Samuel",
        ],
        "correct_idx": 1,
        "reveal_fact": "Queen Esther (Esther 4:14)! Even though God's Name is never written explicitly once in the Megillah, Divine providence is hidden inside every single courageous human choice.",
        "source_ref": "Esther 2:7 · 4:14",
        "art": "/art/esther-shushan.jpg",
    },
    {
        "id": "torah-numbers-parashot",
        "parashot": ["bereishit", "vayetzei"],
        "badge": "🔢 Torah by the Numbers",
        "question": "How many weekly Torah portions (Parashiyot) divide the Five Books of Moses across the Jewish year?",
        "options": [
            "24 portions — two every month",
            "54 portions — read in sync by every synagogue across the entire world!",
            "100 portions — read over two years",
        ],
        "correct_idx": 1,
        "reveal_fact": "54 Parashiyot! Whether you walk into a synagogue in Brussels, Jerusalem, New York, or Tokyo this Shabbat, every single congregation opens the Torah to the exact same portion!",
        "source_ref": "Annual Torah Reading Cycle",
        "art": "/art/sacred-symbols.jpg",
    },
    {
        "id": "sea-nachshon",
        "parashot": ["beshalach", "vayetzei"],
        "badge": "🌊 Midrash Action Moment",
        "question": "According to the Talmud, what happened right BEFORE the Red Sea actually split into two walls of water?",
        "options": [
            "The sea parted while Israel was still miles away",
            "Nachshon ben Aminadav bravely walked into the water up to his chin — and THEN it split!",
            "Moses built a wooden bridge across the shore",
        ],
        "correct_idx": 1,
        "reveal_fact": "Talmud Sotah 37a! Miracles rarely open while you stand safely on dry land waiting for guarantees — take the first courageous step forward, and the path opens!",
        "source_ref": "Exodus 14:15 · Talmud Sotah 37a",
        "art": "/art/exodus-sea.jpg",
    },
    {
        "id": "david-stones",
        "parashot": ["vayetzei", "korach"],
        "badge": "🎵 Unexpected Torah Detail",
        "question": "When young shepherd David walked down to face Goliath, why did he refuse King Saul's heavy royal armor?",
        "options": [
            "It was too small for David",
            "David knew you win your biggest battles by being authentically yourself, not wearing someone else's armor",
            "Saul forgot to bring a helmet",
        ],
        "correct_idx": 1,
        "reveal_fact": "I Samuel 17:39! David took off the king's bronze armor and used the five smooth stones and sling he had practiced with every day. Don't imitate someone else's tools — master your own gift!",
        "source_ref": "I Samuel 17:38–40",
        "art": "/art/david-harp.jpg",
    },
    {
        "id": "vayishlach-three-prep",
        "parashot": ["vayishlach"],
        "badge": "Parashat Vayishlach Strategy",
        "question": "Before meeting his estranged brother Esau (who was approaching with 400 men), what THREE preparations did Jacob make?",
        "options": [
            "Gifts for peace, heartfelt prayer, and practical readiness for defense",
            "He hid in a cave and refused to send any message",
            "He built a tall brick wall across the Jordan River",
        ],
        "correct_idx": 0,
        "reveal_fact": "Rashi on Genesis 32:9 highlights Jacob's timeless three-part leadership playbook: diplomacy (gifts), spiritual grounding (prayer), and practical preparation — never relying on miracles alone!",
        "source_ref": "Genesis 32:8–12 · Rashi",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "id": "vayishlach-gid-hanasheh",
        "parashot": ["vayishlach"],
        "badge": "Kosher Law Origin",
        "question": "Because the angel struck Jacob's hip socket while wrestling until dawn at the Jabbok River, what mitzvah do Jews observe to this very day?",
        "options": [
            "Not eating the sciatic nerve (Gid HaNasheh) of an animal",
            "Lighting an extra Shabbat candle on Friday night",
            "Wearing blue sandals on Rosh Chodesh",
        ],
        "correct_idx": 0,
        "reveal_fact": "Genesis 32:33! Even a battle scar becomes a memorial of resilience — reminding every generation that Jacob walked away limping yet victorious and blessed as 'Israel'!",
        "source_ref": "Genesis 32:33",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "id": "vayishlach-esau-dots",
        "parashot": ["vayishlach"],
        "badge": "Torah Scroll Mystery!",
        "question": "In a handwritten Sefer Torah, there are 6 mysterious dots printed directly ABOVE the Hebrew word 'And Esau kissed him' (וַיִּשָּׁקֵהוּ). Why?",
        "options": [
            "An ancient scribal mark inviting us to pause: was the kiss sincere, or complicated?",
            "To mark the exact midpoint of the Book of Genesis",
            "Because the scribe ran out of ink on parchment",
        ],
        "correct_idx": 0,
        "reveal_fact": "Rashi cites two Sages on Genesis 33:4: one says Esau's heart truly softened in that moment; another says the dots show mixed motives. Either way, Torah invites us to read human relationships with nuance!",
        "source_ref": "Genesis 33:4 · Rashi",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "id": "vayishlach-small-jars",
        "parashot": ["vayishlach"],
        "badge": "Talmud Surprise",
        "question": "Why was Jacob left completely alone at night by the Jabbok River right before wrestling the angel?",
        "options": [
            "Talmud (Chullin 91a) says he crossed back for 'small earthenware jars' — respecting every honestly earned blessing",
            "He lost his map in the desert wind",
            "His family left early without waking him",
        ],
        "correct_idx": 0,
        "reveal_fact": "Talmud Chullin 91a! Righteous people treasure even modest, honestly earned possessions because nothing gained with integrity is ever wasted — and that small detour led to receiving the name Israel!",
        "source_ref": "Genesis 32:25 · Talmud Chullin 91a",
        "art": "/art/abraham-stars.jpg",
    },
    {
        "id": "chanukah-shamash",
        "parashot": ["miketz", "vayishlach", "vayeshev"],
        "badge": "Chanukah Light Secret",
        "question": "Why do we light ONE MORE candle every night of Chanukah (1 → 8) instead of starting with 8 and counting down?",
        "options": [
            "School of Hillel ruled: 'In matters of holiness, we always increase light — never diminish it!'",
            "Because oil jars only held enough for one wick on night one",
            "So children can practice counting backwards on Purim",
        ],
        "correct_idx": 0,
        "reveal_fact": "Talmud Shabbat 21b ('Ma'alin BaKodesh')! Just like a candle loses nothing by lighting another candle, spiritual growth and kindness are meant to grow brighter every single day.",
        "source_ref": "Talmud Shabbat 21b",
        "art": "/art/chanukah-window-menorah.jpg",
    },
    {
        "id": "vayeshev-spices-rashi",
        "parashot": ["vayeshev"],
        "badge": "Parashat Vayeshev · Rashi's Secret",
        "question": "Why does the Torah specifically tell us the Ishmaelite camel caravan carried sweet spices, balm, and myrrh (Genesis 37:25)?",
        "options": [
            "Rashi explains traders usually carried foul tar — G-d sent sweet spices so Joseph would travel with gentle Providence!",
            "Because Joseph asked to become a perfume merchant in Canaan",
            "To list ancient shipping tariffs along the Jordan River",
        ],
        "correct_idx": 0,
        "reveal_fact": "Rashi on Genesis 37:25! Even inside Joseph's hardest hour, Hashgachah Pratit (loving Divine Providence) cushioned his road with pleasant fragrance — proving mercy is quietly active even when we can't yet see the whole story.",
        "source_ref": "Genesis 37:25 · Rashi",
        "art": "/art/joseph-pit-caravan.jpg",
    },
    {
        "id": "vayeshev-empty-pit",
        "parashot": ["vayeshev"],
        "badge": "Parashat Vayeshev · Talmud Insight",
        "question": "Genesis 37:24 says 'The pit was empty; there was no water in it.' Why does the Torah state BOTH 'empty' and 'no water'?",
        "options": [
            "Talmud Shabbat 22a teaches: there was no water (Torah), yet snakes and scorpions were inside — where Torah leaves, danger enters!",
            "Because it had rained the previous night in Dothan",
            "To remind travelers always to pack extra drinking canteens",
        ],
        "correct_idx": 0,
        "reveal_fact": "Rashi citing Shabbat 22a! Torah is compared to living water — and keeping our minds and homes filled with warmth, learning, and kindness naturally leaves no room for negativity.",
        "source_ref": "Genesis 37:24 · Shabbat 22a",
        "art": "/art/joseph-silver-coins-midianites.jpg",
    },
    {
        "id": "vayeshev-judah-tamar",
        "parashot": ["vayeshev"],
        "badge": "Parashat Vayeshev · Leadership Lesson",
        "question": "When Tamar discreetly returned Judah's signet ring, cord, and staff instead of shaming him publicly, what did Judah declare?",
        "options": [
            "\"Tzadkah Mimeni — She is more righteous than I!\" — choosing truth over ego and earning eternal kingship",
            "He denied owning the signet ring and left the court",
            "He asked his brothers to vote on a new tribal emblem",
        ],
        "correct_idx": 0,
        "reveal_fact": "Genesis 38:26 & Talmud Sotah 10b! From Tamar we learn never to humiliate another person in public — and from Judah we learn that courageously admitting a mistake makes someone truly worthy to lead.",
        "source_ref": "Genesis 38:26 · Sotah 10b",
        "art": "/art/judah-tamar-signet-staff.jpg",
    },
    {
        "id": "vayeshev-prison-question",
        "parashot": ["vayeshev", "miketz"],
        "badge": "Parashat Vayeshev · Empathy Key",
        "question": "Unjustly locked in an Egyptian dungeon, what simple caring question did Joseph ask two fellow prisoners that ultimately led him to Pharaoh's palace?",
        "options": [
            "\"Why do your faces look troubled today?\" — noticing someone else's sadness even in his own pain",
            "\"How many guards work the midnight watch?\"",
            "\"Do you know how much wheat sells for in Hebron?\"",
        ],
        "correct_idx": 0,
        "reveal_fact": "Genesis 40:7! Chassidic masters marvel that Joseph's rise from prisoner to Viceroy began with simple empathy — asking why a neighbor looked sad even when he had every reason to focus only on himself.",
        "source_ref": "Genesis 40:7 · Chassidus",
        "art": "/art/joseph-prison-dreams.jpg",
    },
    {
        "id": "pesach-four-questions",
        "parashot": ["bo", "beshalach"],
        "badge": "Passover Seder Secret",
        "question": "Why does the Passover Haggadah begin with a CHILD asking four curious questions instead of an adult lecturing?",
        "options": [
            "Because Jewish learning is fueled by curiosity — asking great questions is how freedom stays alive!",
            "Because children stayed awake longer than adults",
            "So the meal would finish faster",
        ],
        "correct_idx": 0,
        "reveal_fact": "Exodus 13:14 ('When your child asks you tomorrow...'). In Judaism, a sincere question is never a threat to faith — it is the spark that lights the whole table!",
        "source_ref": "Exodus 13:14 · Pesachim 116a",
        "art": "/art/exodus-sea.jpg",
    },
    {
        "id": "sinai-naaseh",
        "parashot": ["yitro", "mishpatim"],
        "badge": "Mount Sinai Moment",
        "question": "At Mount Sinai, the Jewish people amazed the angels by answering in reverse order: 'Na'aseh v'Nishma' — what does that mean?",
        "options": [
            "'We will DO first, and through doing we will UNDERSTAND deeply!'",
            "'We will study for ten years before taking one step'",
            "'We will listen only on holidays'",
        ],
        "correct_idx": 0,
        "reveal_fact": "Exodus 24:7! Sometimes you only truly understand kindness, Shabbat, or courage by stepping in and practicing it — action unlocks wisdom that theory alone can never reach.",
        "source_ref": "Exodus 24:7 · Shabbat 88a",
        "art": "/art/sinai-tablets.jpg",
    },
    {
        "id": "leviticus-love-neighbor",
        "parashot": ["kedoshim", "acharei-mot"],
        "badge": "Rabbi Akiva's Great Rule",
        "question": "Which single three-word Hebrew verse from Leviticus did Rabbi Akiva call 'The Great Foundation of the Entire Torah'?",
        "options": [
            "'V'ahavta L'rei'acha Kamocha' — Love your neighbor as yourself (Leviticus 19:18)",
            "'And there was light' (Genesis 1:3)",
            "'Open the gates' (Psalm 118:19)",
        ],
        "correct_idx": 0,
        "reveal_fact": "Leviticus 19:18! And Hillel put it in one unforgettable sentence: 'What is hateful to you, do not do to anyone else — the rest is commentary; now go and learn!'",
        "source_ref": "Leviticus 19:18 · Talmud Shabbat 31a",
        "art": "/art/sacred-symbols.jpg",
    },
    {
        "id": "numbers-priestly-blessing",
        "parashot": ["naso", "vayishlach"],
        "badge": "Archaeology Meets Torah!",
        "question": "What is the OLDEST surviving biblical verse ever discovered by archaeologists (carved on tiny silver scrolls in Jerusalem ~2,600 years ago)?",
        "options": [
            "The Priestly Blessing (Numbers 6:24–26: 'May God bless you and guard you...')",
            "The story of Jonah and the Whale",
            "The Song of Solomon",
        ],
        "correct_idx": 0,
        "reveal_fact": "The Ketef Hinnom Silver Scrolls (c. 600 BCE, Jerusalem Museum)! Word-for-word identical to the exact Hebrew Priestly Blessing parents still whisper over their children every Friday night!",
        "source_ref": "Numbers 6:24–26 · Ketef Hinnom Scrolls",
        "art": "/art/jerusalem-scroll.jpg",
    },
    {
        "id": "deut-choose-life",
        "parashot": ["nitzavim", "reeh"],
        "badge": "Moses's Final Charge",
        "question": "In Moses's farewell speech in Deuteronomy 30, after laying out blessing and challenge before humanity, what 2-word advice does he give?",
        "options": [
            "'U'vacharta BaChayim' — CHOOSE LIFE!",
            "'Hide from the world'",
            "'Wait for fortune'",
        ],
        "correct_idx": 0,
        "reveal_fact": "Deuteronomy 30:19! Judaism's ultimate vision is radically life-affirming: free will is real, every morning is a fresh choice, and we are called to choose life, dignity, and hope.",
        "source_ref": "Deuteronomy 30:19",
        "art": "/art/promised-land.jpg",
    },
    {
        "id": "pirkei-avot-if-not-now",
        "parashot": ["vayishlach", "vayetzei", "bereishit"],
        "badge": "Pirkei Avot Classic",
        "question": "Hillel asked: 'If I am not for myself, who will be for me? If I am only for myself, what am I?' — How does he finish this famous triad?",
        "options": [
            "'And if not NOW — WHEN?!'",
            "'And if not tomorrow, next month'",
            "'And if not easy, wait'",
        ],
        "correct_idx": 0,
        "reveal_fact": "Pirkei Avot 1:14! Self-respect + responsibility for others + urgency right now — three timeless pillars of Jewish leadership in 18 words.",
        "source_ref": "Pirkei Avot 1:14",
        "art": "/art/jerusalem-scroll.jpg",
    },
    {
        "id": "jonah-yom-kippur",
        "parashot": ["haazinu", "vayishlach"],
        "badge": "Yom Kippur Connection",
        "question": "Why do synagogues read the entire Book of Jonah on Yom Kippur afternoon?",
        "options": [
            "To show nobody can run from their purpose, and genuine change (Teshuvah) is ALWAYS welcomed — even for Nineveh!",
            "Because Yom Kippur is celebrated beside the ocean",
            "Because Jonah was the first High Priest",
        ],
        "correct_idx": 0,
        "reveal_fact": "Book of Jonah 3–4! God's compassion extends to every person and city on earth — reminding us at the peak of Yom Kippur that sincere turning always opens the gates of mercy.",
        "source_ref": "Jonah 3:10 · 4:11",
        "art": "/art/exodus-sea.jpg",
    },
    {
        "id": "solomon-listening-heart",
        "parashot": ["miketz", "terumah", "vayishlach"],
        "badge": "👑 King Solomon's Secret",
        "question": "When God told young King Solomon in a dream 'Ask for anything you wish!', what single gift did Solomon ask for above wealth or long life?",
        "options": [
            "A 'Lev Shome'a' — a listening, discerning heart to judge fairly",
            "A golden palace taller than Egypt's pyramids",
            "An unstoppable army of ten thousand chariots",
        ],
        "correct_idx": 0,
        "reveal_fact": "I Kings 3:9! Solomon asked for a 'listening heart' (לֵב שֹׁמֵעַ). In a noisy world where everyone wants to speak, deep listening is the crown of wisdom!",
        "source_ref": "I Kings 3:5–12",
        "art": "/art/solomon-temple.jpg",
    },
]

CHARACTER_SCENES = [
    {
        "id": "scene-jacob-beitel",
        "parashot": ["vayetzei"],
        "title": "Awakening at the Gate of Heaven",
        "he_title": "אָכֵן יֵשׁ ה׳ בַּמָּקוֹם הַזֶּה",
        "ref": "Genesis 28:12–17",
        "art": "/art/jacobs-ladder.jpg",
        "left": {"name": "Jacob (Ya'akov)", "he": "יַעֲקֹב", "role": "Traveler in Exile", "badge": "🏕"},
        "right": {"name": "Heavenly Messengers", "he": "מַלְאֲכֵי אֱלֹהִים", "role": "Ascending & Descending", "badge": "✨"},
        "beats": [
            {"side": "left", "speaker": "Jacob wakes from his dream", "line": "\"Surely God is present in this very place — and I, I did not even know it!\""},
            {"side": "right", "speaker": "The Ladder Vision", "line": "Rooted on cold desert stone, its summit touches Heaven — bridging ordinary human effort with Divine purpose."},
            {"side": "spark", "speaker": "Rashi & Today's Takeaway", "line": "You don't need a marble palace to feel sacredness. Even a lonely stone on the road can become Beit El — a House of God."},
        ],
    },
    {
        "id": "scene-jacob-laban",
        "parashot": ["vayetzei"],
        "title": "The Peace Pillar at Gal-ed",
        "he_title": "וְעַתָּה לְכָה נִכְרְתָה בְרִית",
        "ref": "Genesis 31:44–52",
        "art": "/art/jacobs-ladder.jpg",
        "left": {"name": "Jacob", "he": "יַעֲקֹב", "role": "Calls it 'Gal-ed' (Hebrew)", "badge": "✡"},
        "right": {"name": "Laban", "he": "לָבָן", "role": "Calls it 'Yegar-Sahaduta' (Aramaic)", "badge": "🪨"},
        "beats": [
            {"side": "right", "speaker": "Laban", "line": "\"Come now, let us make a covenant, you and I — let this mound of stones stand as witness between us.\""},
            {"side": "left", "speaker": "Jacob", "line": "\"Neither of us will cross this mound with harm. We set clear, honest boundaries — and share a meal in peace.\""},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Healthy peace doesn't erase differences or ignore past hurt — it sets clear boundaries in writing and chooses dignity over endless conflict."},
        ],
    },
    {
        "id": "scene-moses-bush",
        "parashot": ["shemot", "vayetzei"],
        "title": "Here I Am — At the Burning Bush",
        "he_title": "הִנֵּנִי · וְהַסְּנֶה אֵינֶנּוּ אֻכָּל",
        "ref": "Exodus 3:2–12",
        "art": "/art/burning-bush.jpg",
        "left": {"name": "Moses (Moshe)", "he": "מֹשֶׁה", "role": "Humble Shepherd", "badge": "🌿"},
        "right": {"name": "The Unconsumed Flame", "he": "הַסְּנֶה הַבּוֹעֵר", "role": "Voice from the Bush", "badge": "🔥"},
        "beats": [
            {"side": "left", "speaker": "Moses stops & turns aside", "line": "\"Let me pause and look closely at this wonder — why is the thorny bush burning yet never consumed?\""},
            {"side": "right", "speaker": "The Call to Lead", "line": "\"Who am I to go to Pharaoh?\" — \"I will be with you.\" Moses notices one lost lamb and earns the mission of a nation."},
            {"side": "spark", "speaker": "Rashi & Today's Takeaway", "line": "Great moments begin when you slow down enough to notice what everyone else walks past — and answer 'Hineni' (Here I am)."},
        ],
    },
    {
        "id": "scene-abraham-stars",
        "parashot": ["lech-lecha", "vayera", "vayetzei"],
        "title": "Step Outside & Count the Stars",
        "he_title": "הַבֶּט־נָא הַשָּׁמַיְמָה וּסְפֹר הַכּוֹכָבִים",
        "ref": "Genesis 15:5",
        "art": "/art/abraham-stars.jpg",
        "left": {"name": "Abraham & Sarah", "he": "אַבְרָהָם וְשָׂרָה", "role": "Pioneers of Faith", "badge": "⛺"},
        "right": {"name": "The Infinite Sky", "he": "כּוֹכְבֵי הַשָּׁמַיִם", "role": "Covenant Promise", "badge": "⭐"},
        "beats": [
            {"side": "left", "speaker": "Abraham's Honest Doubt", "line": "\"I am growing old and still have no child — how can my legacy possibly endure?\""},
            {"side": "right", "speaker": "Lift Your Eyes Upward", "line": "\"Step outside your narrow calculations! Look up at the heavens and count the stars — so shall your descendants be.\""},
            {"side": "spark", "speaker": "In Today's Terms", "line": "When you feel trapped by your current limits, step outside the spreadsheet, lift your gaze, and remember your impact travels further than you can see."},
        ],
    },
    {
        "id": "scene-ruth-naomi",
        "parashot": ["bamidbar", "vayetzei"],
        "title": "Wherever You Go, I Will Go",
        "he_title": "כִּי אֶל־אֲשֶׁר תֵּלְכִי אֵלֵךְ",
        "ref": "Ruth 1:16–17",
        "art": "/art/ruth-harvest.jpg",
        "left": {"name": "Ruth", "he": "רוּת", "role": "Embodiment of Chesed", "badge": "🌾"},
        "right": {"name": "Naomi", "he": "נָעֳמִי", "role": "Returning to Bethlehem", "badge": "🕊"},
        "beats": [
            {"side": "right", "speaker": "Naomi", "line": "\"Turn back, my daughter — I have nothing left to offer you. Go home to comfort and security.\""},
            {"side": "left", "speaker": "Ruth", "line": "\"Do not urge me to leave you! Wherever you go, I will go; your people shall be my people, and your God my God.\""},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Quiet, unselfish loyalty when nobody is applauding literally changed history — from Ruth's kindness came King David."},
        ],
    },
    {
        "id": "scene-david-harp",
        "parashot": ["korach", "vayetzei"],
        "title": "Courage & Song Before Dawn",
        "he_title": "עוּרָה כְבוֹדִי · אָעִירָה שָּׁחַר",
        "ref": "Psalm 57:9 · I Samuel 17",
        "art": "/art/david-harp.jpg",
        "left": {"name": "King David", "he": "דָּוִד הַמֶּלֶךְ", "role": "Sweet Singer of Israel", "badge": "🎵"},
        "right": {"name": "The Midnight Harp", "he": "כִּנּוֹר דָּוִד", "role": "Awakening the Dawn", "badge": "👑"},
        "beats": [
            {"side": "left", "speaker": "David's Secret (Talmud Berakhot 3b)", "line": "\"I do not wait for the dawn to wake me — I wake the dawn with music, gratitude, and Torah study!\""},
            {"side": "right", "speaker": "The North Wind", "line": "At midnight a breeze brushed the harp strings over David's bed, turning quiet night hours into the Psalms sung worldwide today."},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Don't let the day's noise dictate your mood — set your own inner rhythm first thing in the morning."},
        ],
    },
    {
        "id": "scene-jacob-wrestle",
        "parashot": ["vayishlach"],
        "title": "Wrestling Until Dawn at the Jabbok",
        "he_title": "לֹא אֲשַׁלֵּחֲךָ כִּי אִם־בֵּרַכְתָּנִי",
        "ref": "Genesis 32:25–31",
        "art": "/art/jacobs-ladder.jpg",
        "left": {"name": "Jacob → Israel", "he": "יִשְׂרָאֵל", "role": "Wrestler Who Prevails", "badge": "🔥"},
        "right": {"name": "Angel of Night", "he": "שַׂר שֶׁל עֵשָׂו", "role": "Guardian of Struggle", "badge": "🌌"},
        "beats": [
            {"side": "right", "speaker": "As Dawn Breaks", "line": "\"Let me go, for the morning star has risen!\" — Yet Jacob refuses to quit even with an injured hip."},
            {"side": "left", "speaker": "Jacob's Demand", "line": "\"I will NOT let you go unless you bless me!\" — \"Your name shall now be Yisrael — you struggled and prevailed.\""},
            {"side": "spark", "speaker": "Rashi & Today's Takeaway", "line": "Never walk away from a hard season empty-handed — extract a blessing, a lesson, and a stronger identity from every struggle."},
        ],
    },
    {
        "id": "scene-jacob-esau-reunion",
        "parashot": ["vayishlach"],
        "title": "After Twenty Years — Brothers Embrace",
        "he_title": "וַיָּרָץ עֵשָׂו לִקְרָאתוֹ וַיְחַבְּקֵהוּ",
        "ref": "Genesis 33:1–11",
        "art": "/art/abraham-stars.jpg",
        "left": {"name": "Jacob (Israel)", "he": "יַעֲקֹב", "role": "Humble & Prepared", "badge": "🕊"},
        "right": {"name": "Esau", "he": "עֵשָׂו", "role": "Approaching with 400 Men", "badge": "🤝"},
        "beats": [
            {"side": "right", "speaker": "An Unexpected Reunion", "line": "Esau ran to meet Jacob, threw his arms around his neck, kissed him, and both brothers wept together."},
            {"side": "left", "speaker": "Jacob's Words", "line": "\"Seeing your face is like seeing the face of God, because you have received me with grace. Please accept my gift.\""},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Preparation, humility, and genuine warmth can melt twenty-year-old resentments — even when we still walk separate roads in peace."},
        ],
    },
    {
        "id": "scene-joseph-reveal",
        "parashot": ["vayigash", "miketz"],
        "title": "Ani Yosef — I Am Your Brother Joseph!",
        "he_title": "אֲנִי יוֹסֵף הַעוֹד אָבִי חָי",
        "ref": "Genesis 45:1–8",
        "art": "/art/joseph-reveals-ani-yosef.jpg",
        "left": {"name": "Joseph (Viceroy)", "he": "יוֹסֵף הַצַּדִּיק", "role": "Ruler of Egypt", "badge": "👑"},
        "right": {"name": "Judah & Brothers", "he": "יְהוּדָה וְאֶחָיו", "role": "Standing for Benjamin", "badge": "🛡"},
        "beats": [
            {"side": "right", "speaker": "Judah Steps Forward", "line": "\"Take me as a servant instead of Benjamin — I cannot bear to see our father's heart break again!\""},
            {"side": "left", "speaker": "Joseph Weeps & Reveals Himself", "line": "\"I am Joseph! Is my father still alive? Do not be angry with yourselves — God sent me ahead to save lives!\""},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Real teshuvah (change) is proven when faced with the same test twice and choosing courage — and real greatness forgives."},
        ],
    },
    {
        "id": "scene-miriam-sea",
        "parashot": ["beshalach"],
        "title": "Miriam's Timbrels at the Sea",
        "he_title": "וַתִּקַּח מִרְיָם הַנְּבִיאָה אֶת־הַתֹּף",
        "ref": "Exodus 15:20–21",
        "art": "/art/exodus-sea.jpg",
        "left": {"name": "Miriam the Prophetess", "he": "מִרְיָם הַנְּבִיאָה", "role": "Keeper of Hope", "badge": "🥁"},
        "right": {"name": "Women of Israel", "he": "נְשֵׁי יִשְׂרָאֵל", "role": "Singing Across the Sea", "badge": "🌊"},
        "beats": [
            {"side": "left", "speaker": "Rashi's Astonishing Detail", "line": "Where did Miriam get musical instruments in the middle of fleeing Egypt? She packed timbrels BEFORE the miracle even happened!"},
            {"side": "right", "speaker": "The Song of Freedom", "line": "\"Sing to God, for He has triumphed gloriously!\" Music and gratitude turned terror into an eternal anthem."},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Optimism isn't naive — packing your tambourine while still in Egypt means believing a breakthrough is coming before you see it."},
        ],
    },
    {
        "id": "scene-esther-mordechai",
        "parashot": ["tetzaveh", "vayishlach"],
        "title": "For Such a Time as This",
        "he_title": "וּמִי יוֹדֵעַ אִם־לְעֵת כָּזֹאת",
        "ref": "Esther 4:13–16",
        "art": "/art/esther-shushan.jpg",
        "left": {"name": "Queen Esther", "he": "אֶסְתֵּר הַמַּלְכָּה", "role": "Courageous Advocate", "badge": "👑"},
        "right": {"name": "Mordechai", "he": "מָרְדְּכַי הַיְּהוּדִי", "role": "Voice of Conscience", "badge": "📜"},
        "beats": [
            {"side": "right", "speaker": "Mordechai's Challenge", "line": "\"Do not stay silent! Who knows if you were placed in the palace for this exact moment in history?\""},
            {"side": "left", "speaker": "Esther's Resolve", "line": "\"Gather every Jew in Shushan to unite and fast with me — then I will go to the king, unafraid.\""},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Your unique position, skills, and voice right now are not accidental — courage begins the moment you refuse to stay silent."},
        ],
    },
    {
        "id": "scene-elijah-whisper",
        "parashot": ["pinchas", "vayishlach"],
        "title": "The Still, Small Voice on Mount Horeb",
        "he_title": "קוֹל דְּמָמָה דַקָּה",
        "ref": "I Kings 19:9–13",
        "art": "/art/elijah-horeb.jpg",
        "left": {"name": "Prophet Elijah", "he": "אֵלִיָּהוּ הַנָּבִיא", "role": "Seeking Truth", "badge": "⛰"},
        "right": {"name": "The Gentle Whisper", "he": "קוֹל דְּמָמָה דַקָּה", "role": "After Wind & Fire", "badge": "✨"},
        "beats": [
            {"side": "left", "speaker": "Elijah Exhausted in the Cave", "line": "A mighty wind shattered rocks, an earthquake shook the mountain, and fire roared — yet God was not in any of them."},
            {"side": "right", "speaker": "Then Came Stillness", "line": "After the fire came a soft, quiet whisper — and Elijah wrapped his cloak and stepped out to listen."},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Turn down the noise of endless alerts and outrage — the deepest clarity in life almost always arrives in quiet stillness."},
        ],
    },
    {
        "id": "scene-joshua-caleb",
        "parashot": ["shelach"],
        "title": "Seeing Giants vs. Seeing Possibility",
        "he_title": "עָלֹה נַעֲלֶה וְיָרַשְׁנוּ אֹתָהּ",
        "ref": "Numbers 13:30–14:9",
        "art": "/art/promised-land.jpg",
        "left": {"name": "Caleb & Joshua", "he": "כָּלֵב וִיהוֹשֻׁעַ", "role": "Voices of Courage", "badge": "🧭"},
        "right": {"name": "The Ten Spies", "he": "הַמְּרַגְּלִים", "role": "Overwhelmed by Fear", "badge": "🍇"},
        "beats": [
            {"side": "right", "speaker": "The Fearful Report", "line": "\"The cities are fortified and we looked like grasshoppers in our own eyes — so we looked to them!\""},
            {"side": "left", "speaker": "Caleb Silences the Crowd", "line": "\"We can surely go up and inherit this good land! Do not let fear shrink your spirit — God is with us!\""},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Notice the Torah's psychology: 'we were grasshoppers in OUR OWN eyes first.' How you see yourself shapes every room you enter."},
        ],
    },
    {
        "id": "scene-joseph-dreams",
        "parashot": ["vayeshev"],
        "title": "Joseph's Twin Dreams — Sheaves on Earth & Stars in Heaven",
        "he_title": "וַיַּחֲלֹם יוֹסֵף חֲלוֹם",
        "ref": "Genesis 37:5–11",
        "art": "/art/vayeshev-sheaves-stars.jpg",
        "left": {"name": "Joseph (Yosef HaTzaddik)", "he": "יוֹסֵף הַצַּדִּיק", "role": "Young Dreamer", "badge": "🌾"},
        "right": {"name": "Jacob & the Brothers", "he": "יַעֲקֹב וְאֶחָיו", "role": "Listening & Pondering", "badge": "✨"},
        "beats": [
            {"side": "left", "speaker": "Joseph Shares Both Dreams", "line": "\"First my wheat sheaf rose tall while yours bowed — then the sun, moon, and eleven stars bowed down!\""},
            {"side": "right", "speaker": "Jacob Keeps the Matter in Heart", "line": "While the brothers grew jealous, Jacob quietly treasured the dream (Rashi: waiting expectantly to see how it would unfold)."},
            {"side": "spark", "speaker": "Chassidus & Today's Terms", "line": "Wheat represents earthly bread; stars represent heavenly light. Joseph's mission was uniting honest work on earth with spiritual vision."},
        ],
    },
    {
        "id": "scene-joseph-pit-spices",
        "parashot": ["vayeshev"],
        "title": "The Dry Cistern & Caravan of Fragrant Spices",
        "he_title": "וְהַבּוֹר רֵק אֵין בּוֹ מָיִם",
        "ref": "Genesis 37:21–28",
        "art": "/art/joseph-pit-caravan.jpg",
        "left": {"name": "Reuben", "he": "רְאוּבֵן", "role": "Seeking to Rescue", "badge": "🛡"},
        "right": {"name": "Spice Caravan to Egypt", "he": "אֹרְחַת יִשְׁמְעֵאלִים", "role": "Hidden Providence", "badge": "🐪"},
        "beats": [
            {"side": "left", "speaker": "Reuben Intervenes", "line": "\"Do not shed blood! Cast him into this dry pit\" — planning secretly to return and bring Joseph safely back to Jacob."},
            {"side": "right", "speaker": "Rashi's Astonishing Detail", "line": "Ishmaelite traders normally carried foul tar — yet G-d sent sweet spices, balm, and myrrh so Joseph would travel with dignity!"},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Even inside our hardest, most unexpected chapters, small mercies of Hashgachah Pratit (Divine Providence) are quietly cushioning the road."},
        ],
    },
    {
        "id": "scene-judah-tamar-truth",
        "parashot": ["vayeshev"],
        "title": "Signet, Cord & Staff — \"She Is More Righteous Than I!\"",
        "he_title": "צָדְקָה מִמֶּנִּי",
        "ref": "Genesis 38:18, 25–26",
        "art": "/art/judah-tamar-signet-staff.jpg",
        "left": {"name": "Tamar", "he": "תָּמָר", "role": "Protecting Human Dignity", "badge": "💍"},
        "right": {"name": "Judah", "he": "יְהוּדָה", "role": "Courage to Admit Truth", "badge": "👑"},
        "beats": [
            {"side": "left", "speaker": "Tamar's Quiet Integrity", "line": "Instead of publicly shaming Judah, Tamar sent his signet ring, crimson cord, and staff privately: \"Please recognize whose these are.\""},
            {"side": "right", "speaker": "Judah's Historic Words", "line": "Without a moment's excuse, Judah declared openly: \"Tzadkah Mimeni — She is more righteous than I!\""},
            {"side": "spark", "speaker": "Talmud Sotah 10b & Today", "line": "Admitting a mistake with honesty doesn't weaken leadership — it earned Judah the eternal royal line of King David."},
        ],
    },
    {
        "id": "scene-joseph-prison-empathy",
        "parashot": ["vayeshev", "miketz"],
        "title": "Sunlight in Prison — \"Why Do You Look Troubled Today?\"",
        "he_title": "מַדּוּעַ פְּנֵיכֶם רָעִים הַיּוֹם",
        "ref": "Genesis 40:6–14",
        "art": "/art/joseph-prison-dreams.jpg",
        "left": {"name": "Joseph in Prison", "he": "יוֹסֵף בְּבֵית הַסֹּהַר", "role": "Empathetic Listener", "badge": "☀️"},
        "right": {"name": "Royal Cupbearer & Baker", "he": "שַׂר הַמַּשְׁקִים וְשַׂר הָאוֹפִים", "role": "Troubled Dreamers", "badge": "🍇"},
        "beats": [
            {"side": "left", "speaker": "Joseph Notices Two Sad Faces", "line": "Though unjustly imprisoned himself, Joseph walked in that morning and asked gently: \"Why are your faces downcast today?\""},
            {"side": "right", "speaker": "Interpreting With Faith", "line": "\"Interpretations belong to G-d — tell me your dreams.\" That single act of noticing another's pain opened the door to Pharaoh's palace."},
            {"side": "spark", "speaker": "In Today's Terms", "line": "When you feel stuck in your own hard season, lifting someone else's spirit is often the exact key that frees you."},
        ],
    },
    {
        "id": "scene-chanukah-window-light",
        "parashot": ["vayeshev", "miketz"],
        "title": "Pirsumei Nisa — One More Flame Against Winter Darkness",
        "he_title": "פִּרְסוּמֵי נִיסָא · מַעֲלִין בַּקֹּדֶשׁ",
        "ref": "Talmud Shabbat 21b",
        "art": "/art/chanukah-window-menorah.jpg",
        "left": {"name": "The Elevated Shamash", "he": "שַׁמָּשׁ", "role": "Servant Candle", "badge": "🕯️"},
        "right": {"name": "Eight Growing Flames", "he": "שְׁמוֹנַת נֵרוֹת חֲנֻכָּה", "role": "Light Facing Outward", "badge": "🔥"},
        "beats": [
            {"side": "left", "speaker": "Why By the Window?", "line": "The Chanukah menorah is placed right at the window or doorway facing the dark street — Torah warmth is meant to brighten the world outside."},
            {"side": "right", "speaker": "Adding One Flame Each Night", "line": "We follow Beit Hillel and increase light every evening (Ma'alin BaKodesh) — in goodness, yesterday's light is never enough for today."},
            {"side": "spark", "speaker": "The Rebbe's Lesson", "line": "You never push darkness out of a room with a broom; you simply strike one steady candle of light."},
        ],
    },
    {
        "id": "scene-pharaoh-nile-wisdom",
        "parashot": ["miketz"],
        "title": "Seven Full Ears by the Nile — Turning Dreams Into a Plan",
        "he_title": "בִּלְעָדָי אֱלֹקִים יַעֲנֶה אֶת־שְׁלוֹם פַּרְעֹה",
        "ref": "Genesis 41:14–36",
        "art": "/art/pharaoh-nile-grain-dreams.jpg",
        "left": {"name": "Joseph Before Pharaoh", "he": "יוֹסֵף הַצַּדִּיק", "role": "Humble Strategist", "badge": "🌾"},
        "right": {"name": "Pharaoh of Egypt", "he": "פַּרְעֹה מֶלֶךְ מִצְרַיִם", "role": "Seeking Wisdom", "badge": "🏛️"},
        "beats": [
            {"side": "left", "speaker": "Humility Before the Throne", "line": "Brought straight from prison to Pharaoh, Joseph's first word was 'Bil'adai — Not me! G-d will give Pharaoh a peaceful answer.'"},
            {"side": "right", "speaker": "From Vision to Action", "line": "Joseph didn't just decode the seven lush ears of wheat — he offered a practical plan to store 20% each harvest and save millions from famine."},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Use seasons of abundance intentionally so your wisdom and generosity can nourish others in lean times."},
        ],
    },
    {
        "id": "scene-solomon-temple",
        "parashot": ["miketz", "terumah", "vayishlach"],
        "title": "A Listening Heart & A Light for All Nations",
        "he_title": "לֵב שֹׁמֵעַ · בֵּית תְּפִלָּה לְכָל־הָעַמִּים",
        "ref": "I Kings 3:9 · 8:41–43",
        "art": "/art/solomon-temple.jpg",
        "left": {"name": "King Solomon", "he": "שְׁלֹמֹה הַמֶּלֶךְ", "role": "Builder of Peace", "badge": "🏛"},
        "right": {"name": "The Sanctuary Light", "he": "אוֹר הַמְּנוֹרָה", "role": "Shining Outward", "badge": "🕯"},
        "beats": [
            {"side": "left", "speaker": "Solomon's Prayer at Dedication", "line": "\"Grant Your servant a listening heart — and when a traveler from a distant land comes to pray here, hear them from Heaven!\""},
            {"side": "right", "speaker": "Windows Narrow Inside, Wide Outside", "line": "The Temple's stone windows were carved to radiate the Menorah's warm golden light OUTWARD into Jerusalem and the nations."},
            {"side": "spark", "speaker": "In Today's Terms", "line": "True sanctuary never locks warmth inside — a synagogue, home, or leader shines brightest when its doors and windows radiate kindness outward."},
        ],
    },
    {
        "id": "scene-noah-dove",
        "parashot": ["noach"],
        "title": "The Olive Leaf & Promise of Peace",
        "he_title": "וְהִנֵּה עֲלֵה־זַיִת טָרָף בְּפִיהָ",
        "ref": "Genesis 8:8–12",
        "art": "/art/noah-rainbow.jpg",
        "left": {"name": "Noah", "he": "נֹחַ", "role": "Steward of Renewal", "badge": "⛵"},
        "right": {"name": "The Returning Dove", "he": "הַיּוֹנָה", "role": "Carrying an Olive Leaf", "badge": "🕊"},
        "beats": [
            {"side": "right", "speaker": "Talmud Sanhedrin 108b", "line": "The dove brought back a bitter olive leaf in its beak — choosing a small free meal from God over sweet rations in a cage."},
            {"side": "left", "speaker": "Noah Opens the Ark", "line": "The rainbow arced across the clearing clouds — a universal covenant embracing every nation and creature on earth."},
            {"side": "spark", "speaker": "In Today's Terms", "line": "Independence with integrity beats gilded comfort — and after every storm, green leaves grow again."},
        ],
    },
]

POPUP_INSIGHTS = [
    {"tag": "💡 RASHI WHISPER", "text": "Jacob's ladder stood on earth with its top in heaven — Rashi notes the angels of Israel ascended first, and the angels of the Diaspora descended to guard him."},
    {"tag": "🔤 HEBREW SECRET", "text": "'Gal-ed' (Hebrew) and 'Yegar-Sahaduta' (Aramaic) both mean 'Heap of Witness' — even in exile, Jacob kept Hebrew alive."},
    {"tag": "✡ SYMBOL FACT", "text": "A Mezuzah is mounted diagonally as a loving compromise between Rashi (vertical) and his grandson Rabbeinu Tam (horizontal) — peace beats winning!"},
    {"tag": "✨ APPLY IT TODAY", "text": "You don't need perfect surroundings to find holiness — Jacob discovered 'the Gate of Heaven' sleeping on a cold stone."},
    {"tag": "🕯 SHABBAT WISDOM", "text": "In the Temple, the windows were narrow inside and wide outside — designed so the Menorah's light would shine OUT into the world."},
    {"tag": "📖 DID YOU KNOW?", "text": "A Sefer Torah has 304,805 handwritten Hebrew letters — if even ONE letter is missing, the scroll is incomplete, just like every member of a community."},
    {"tag": "🌿 MIDRASH SPARK", "text": "God spoke to Moses from a humble thorny bush to teach: true leadership never looks down from a tower — it stands beside people in pain."},
    {"tag": "🌈 RAMBAN INSIGHT", "text": "The Hebrew word 'Keshet' means both rainbow and archer's bow — God turned the bow upward away from earth as an eternal sign of peace."},
    {"tag": "🌾 RUTH'S LESSON", "text": "The Book of Ruth has no miracles of thunder — only quiet human kindness (Chesed), which gave birth to the royal line of King David."},
    {"tag": "🧭 MIZRACH", "text": "From Brussels, facing Jerusalem (Mizrach) is 118° East-Southeast — 3,298 km straight toward Har HaBayit."},
    {"tag": "⭐ PIRKEI AVOT", "text": "\"Who is wise? One who learns from every person. Who is rich? One who rejoices in their portion.\" (Pirkei Avot 4:1)"},
    {"tag": "🔥 VAYISHLACH PLAYBOOK", "text": "Facing Esau's 400 men, Jacob modeled timeless leadership: diplomacy (gifts), heartfelt prayer, and practical preparation — never relying on miracles alone!"},
    {"tag": "✨ WRESTLE & PREVAIL", "text": "Jacob demanded 'I will not let you go until you bless me!' (Genesis 32:27) — never walk away from a hard season without extracting growth and blessing."},
    {"tag": "📜 KETEF HINNOM SCROLLS", "text": "The oldest surviving Torah verses ever found (c. 600 BCE silver scrolls in Jerusalem) are word-for-word the Priestly Blessing parents recite every Friday night!"},
    {"tag": "🕯 CHANUKAH PRINCIPLE", "text": "We add one candle every night of Chanukah because of Hillel's rule: 'Ma'alin BaKodesh' — in matters of light and kindness, always go upward!"},
    {"tag": "🥁 MIRIAM'S TIMBREL", "text": "Rashi notes Miriam packed musical instruments BEFORE leaving Egypt — true optimism prepares to celebrate breakthroughs before they arrive."},
    {"tag": "💛 HILLEL'S GOLDEN RULE", "text": "\"What is hateful to you, do not do to another — that is the entire Torah; the rest is commentary. Now go and learn!\" (Shabbat 31a)"},
    {"tag": "🌌 STILL SMALL VOICE", "text": "Elijah learned God was not in the roaring wind, earthquake, or fire — but in the gentle whisper afterward (I Kings 19:12)."},
    {"tag": "📡 BROADCAST READY", "text": "Click '🎬 Present' → '📡 Broadcast Live' to share slides in real time via QR code to phones and linked home nodes!"},
]


HEBREW_WORDS = [
    {
        "word_he": "חֶסֶד", "translit": "Chesed", "pronounce": "KHEH-sed",
        "root": ["ח", "ס", "ד"], "meaning": "Loving-kindness · Unconditional generosity",
        "ref": "Psalm 89:3 · Ruth 1:16",
        "verse": "\"The world is built on Chesed (loving-kindness).\" (Psalm 89:3)",
        "today": "Not just polite charity — Chesed is noticing what someone needs before they ask and showing up with warmth.",
        "art": "/art/ruth-harvest.jpg",
    },
    {
        "word_he": "הִנֵּנִי", "translit": "Hineni", "pronounce": "hee-neh-NEE",
        "root": ["ה", "נ", "ה"], "meaning": "Here I am — fully present, ready to serve",
        "ref": "Genesis 22:1 · Exodus 3:4",
        "verse": "Abraham, Jacob, and Moses all answered God's call with one word: \"Hineni — Here I am!\"",
        "today": "In an age of constant distraction, Hineni means putting down the phone, looking someone in the eye, and being 100% present.",
        "art": "/art/burning-bush.jpg",
    },
    {
        "word_he": "סֻלָּם", "translit": "Sulam", "pronounce": "soo-LAHM",
        "root": ["ס", "ל", "ל"], "meaning": "Ladder · A rising pathway connecting earth and heaven",
        "ref": "Genesis 28:12",
        "verse": "\"A ladder was set on the earth, and its top reached to the heavens.\" (Genesis 28:12)",
        "today": "Growth is a ladder, not an elevator — one honest step upward at a time connects ordinary daily life to higher purpose.",
        "art": "/art/jacobs-ladder.jpg",
    },
    {
        "word_he": "שָׁלוֹם", "translit": "Shalom", "pronounce": "shah-LOHM",
        "root": ["ש", "ל", "ם"], "meaning": "Wholeness · Harmony · Peace",
        "ref": "Numbers 6:26 · Proverbs 3:17",
        "verse": "\"May God lift His countenance upon you and grant you Shalom.\" (Priestly Blessing)",
        "today": "Comes from the root 'Shalem' (complete/whole) — real peace isn't merely the absence of argument, it's making people feel whole.",
        "art": "/art/creation-shabbat.jpg",
    },
    {
        "word_he": "צְדָקָה", "translit": "Tzedakah", "pronounce": "tzeh-dah-KAH",
        "root": ["צ", "ד", "ק"], "meaning": "Righteousness · Justice through giving",
        "ref": "Deuteronomy 16:20 · Proverbs 10:2",
        "verse": "\"Justice, justice shall you pursue.\" (Deuteronomy 16:20)",
        "today": "Unlike English 'charity' (from emotion), Tzedakah comes from 'Tzedek' (justice) — lifting up others is simply setting the world right.",
        "art": "/art/sacred-symbols.jpg",
    },
    {
        "word_he": "שְׁמַע", "translit": "Shema", "pronounce": "sh-MAH",
        "root": ["ש", "מ", "ע"], "meaning": "Listen deeply · Understand · Internalize",
        "ref": "Deuteronomy 6:4",
        "verse": "\"Shema Yisrael — Hear, O Israel: the Lord our God, the Lord is One.\"",
        "today": "In Hebrew, 'hearing' and 'understanding' share the exact same word — true listening changes how we act, not just what hits our ears.",
        "art": "/art/sinai-tablets.jpg",
    },
    {
        "word_he": "תְּשׁוּבָה", "translit": "Teshuvah", "pronounce": "teh-shoo-VAH",
        "root": ["ש", "ו", "ב"], "meaning": "Return · Coming home to your truest self",
        "ref": "Deuteronomy 30:2 · Hosea 14:2",
        "verse": "\"Return, O Israel, to the Lord your God.\" (Haftarah of Parashat Vayetzei, Hosea 14:2)",
        "today": "Not guilt or self-punishment — Teshuvah literally means 'returning home', proving no mistake is ever the end of your story.",
        "art": "/art/jerusalem-scroll.jpg",
    },
    {
        "word_he": "אֱמוּנָה", "translit": "Emunah", "pronounce": "eh-moo-NAH",
        "root": ["א", "מ", "ן"], "meaning": "Faithfulness · Steadfast trust · Reliability",
        "ref": "Exodus 17:12 · Habakkuk 2:4",
        "verse": "Moses's hands remained 'Emunah' (steady) — the same root as 'Amen' and 'craftsman' (Oman).",
        "today": "Faith in Judaism is not blind belief — it's steadfast loyalty and craftsmanship you practice every day, even when skies are cloudy.",
        "art": "/art/abraham-stars.jpg",
    },
    {
        "word_he": "שִׂמְחָה", "translit": "Simchah", "pronounce": "sim-KHAH",
        "root": ["ש", "מ", "ח"], "meaning": "Radiant joy · Gladness of heart",
        "ref": "Psalm 100:2 · Deuteronomy 16:14",
        "verse": "\"Serve God with Simchah (joy); come before Him with song!\" (Psalm 100:2)",
        "today": "Chassidic wisdom teaches that joy isn't a luxury after success — joy is the spiritual fuel that breaks through every barrier.",
        "art": "/art/david-harp.jpg",
    },
    {
        "word_he": "תִּקּוּן", "translit": "Tikkun", "pronounce": "tee-KOON",
        "root": ["ת", "ק", "ן"], "meaning": "Repair · Elevation · Making the world whole",
        "ref": "Aleinu · Genesis 2:15",
        "verse": "\"To work the garden and to guard it.\" (Genesis 2:15)",
        "today": "Every honest act of kindness, craftsmanship, and healing repairs a piece of the world — we are partners in Creation.",
        "art": "/art/noah-rainbow.jpg",
    },
]


# =============================================================================
# STORY ANATOMY: PROTAGONIST, ANTAGONIST, ANGELS & FRIENDS, SETTING, ERA & PATTERNS
# Powers the charming Right-Panel Cast Introductions & Literary Atlas Cards!
# =============================================================================

STORY_ANATOMY = {
    "vayishlach": {
        "title": "Parashat Vayishlach — Story Cast & Literary Atlas",
        "he_title": "פרשת וישלח · דמויות, מלאכים ודפוסים",
        "art": "/art/jacobs-ladder.jpg",
        "protagonist": {
            "name": "Jacob → Israel", "he": "יַעֲקֹב / יִשְׂרָאֵל", "emoji": "🏕", "tag": "⭐ Protagonist",
            "intro": "Returning home after 20 years in exile — transforms from cautious survivor into 'Israel', one who wrestles with adversity and prevails.",
        },
        "antagonist": {
            "name": "Esau & the Night Angel", "he": "עֵשָׂו וְשַׂר הַלַּיְלָה", "emoji": "⚔️", "tag": "⚡ Antagonist / Foil",
            "intro": "Esau marches forward with 400 armed men carrying a 20-year grudge — mirrored spiritually by the mysterious angel wrestling Jacob at the Jabbok until dawn.",
        },
        "angels_and_allies": [
            {"name": "Angels of Mahanaim", "he": "מַלְאֲכֵי אֱלֹהִים", "emoji": "✨", "kind": "angel", "tag": "✨ Angels", "intro": "Literal heavenly messengers whom Jacob sends ahead as ambassadors of peace to Esau (Rashi on Gen. 32:4)!"},
            {"name": "Angel of the Jabbok", "he": "הַמַּלְאָךְ בַּיַּבֹּק", "emoji": "🌌", "kind": "angel", "tag": "✨ Angel", "intro": "The enigmatic nighttime adversary who injures Jacob's hip yet blesses him with the eternal name 'Israel' at sunrise."},
            {"name": "Rachel, Leah & the 12 Children", "he": "רָחֵל, לֵאָה וְהַשְּׁבָטִים", "emoji": "💛", "kind": "ally", "tag": "💛 Family & Allies", "intro": "Jacob's devoted family crossing the Jabbok ford together — the living foundation of the Twelve Tribes of Israel."},
        ],
        "setting": {
            "area": "Mahanaim → Jabbok River Ford → Peniel → Sukkot → Shechem → Road to Bethlehem",
            "region": "Eastern Jordan Crossing into the Land of Canaan (Modern Jordan / Israel)",
            "era": "Patriarchal Era · c. 1700 BCE (20 years after leaving Beersheba)",
            "time_of_day": "Starts in fearful night shadows by the river — culminates at triumphant Dawn (Genesis 32:32)!",
        },
        "patterns": [
            "🔁 Border Angels Pattern: Both when LEAVING Israel (Vayetzei) and RETURNING home (Vayishlach), angels greet Jacob at the threshold!",
            "🔁 Three-Fold Strategy Pattern: Gifts (diplomacy) + Prayer (humility) + Readiness (courage) — Judaism's blueprint for facing any crisis.",
            "🔁 Wounded Yet Blessed Pattern: Jacob walks away with a limp AND a sunrise ('The sun rose upon him') — scars and greatness coexist.",
        ],
    },
    "vayetzei": {
        "title": "Parashat Vayetzei — Story Cast & Literary Atlas",
        "he_title": "פרשת ויצא · דמויות, מלאכים ודפוסים",
        "art": "/art/jacobs-ladder.jpg",
        "protagonist": {
            "name": "Jacob (Ya'akov)", "he": "יַעֲקֹב", "emoji": "🏕", "tag": "⭐ Protagonist",
            "intro": "A lone wanderer fleeing home with only a staff — builds a family of twelve tribes through twenty years of grit and faith.",
        },
        "antagonist": {
            "name": "Laban the Aramean", "he": "לָבָן הָאֲרַמִּי", "emoji": "🎭", "tag": "⚡ Antagonist",
            "intro": "Jacob's cunning uncle who switches brides in the dark and alters Jacob's wages ten times — testing Jacob's honesty and patience.",
        },
        "angels_and_allies": [
            {"name": "Ladder Angels (Beit El)", "he": "מַלְאֲכֵי הַסֻּלָּם", "emoji": "✨", "kind": "angel", "tag": "✨ Angels", "intro": "Angels of Israel ascending while Diaspora angels descend to escort Jacob safely through exile (Rashi Gen. 28:12)."},
            {"name": "Rachel & Leah", "he": "רָחֵל וְלֵאָה", "emoji": "💛", "kind": "ally", "tag": "💛 Allies & Matriarchs", "intro": "Two sisters of fierce compassion and loyalty — Rachel shares secret signs to protect Leah's dignity on her wedding night."},
            {"name": "Angels of Mahanaim", "he": "מַחֲנֵה אֱלֹהִים", "emoji": "🕊", "kind": "angel", "tag": "✨ Angels", "intro": "Welcoming celestial escort greeting Jacob the moment he parts peacefully with Laban and turns toward home."},
        ],
        "setting": {
            "area": "Beersheba → Mount Moriah / Beit El → Well of Haran → Mount Gilead (Gal-ed)",
            "region": "Southern Canaan to Northern Mesopotamia (Paddan-Aram)",
            "era": "Patriarchal Era · c. 1720–1700 BCE",
            "time_of_day": "Sudden sunset on a stone pillow ('The sun set early for him' — Rashi) opening into a starlit ladder dream.",
        },
        "patterns": [
            "🔁 Wellside Meeting Pattern: Just like Rebecca (Gen. 24) and later Zipporah (Ex. 2), destiny sparks beside a desert well of living water!",
            "🔁 Measure-for-Measure (Midah k'Neged Midah): The brother who once used disguise meets Laban's disguise — teaching deep empathy.",
            "🔁 Holiness in Exile Pattern: Even on a cold stone far from home, the Gate of Heaven stands open.",
        ],
    },
    "bereishit": {
        "title": "Parashat Bereishit — Creation, Dignity & Shabbat",
        "he_title": "פרשת בראשית · בריאת העולם והשבת",
        "art": "/art/creation-shabbat.jpg",
        "protagonist": {
            "name": "Adam & Eve (First Humanity)", "he": "אָדָם וְחַוָּה", "emoji": "🌿", "tag": "⭐ Protagonists",
            "intro": "Created in the Divine Image (B'tzelem Elohim) and entrusted with tending and guarding the Garden of Eden.",
        },
        "antagonist": {
            "name": "The Serpent & Temptation", "he": "הַנָּחָשׁ וְיֵצֶר הָרָע", "emoji": "🐍", "tag": "⚡ Foil / Test",
            "intro": "Introduces doubt and envy into Eden — mirroring the inner human struggle between impulse and responsibility.",
        },
        "angels_and_allies": [
            {"name": "Cherubim of Eden", "he": "הַכְּרוּבִים", "emoji": "✨", "kind": "angel", "tag": "✨ Angels", "intro": "Angelic guardians placed at the eastern gate of Eden, keeping the way to the Tree of Life sacred."},
            {"name": "Shabbat — Queen of Time", "he": "שַׁבָּת קֹדֶשׁ", "emoji": "🕯", "kind": "ally", "tag": "💛 Sacred Partner", "intro": "The very first thing declared holy in Torah (Gen. 2:3) — humanity's weekly cathedral in time."},
        ],
        "setting": {
            "area": "Formless Cosmos → Garden of Eden (Four Rivers) → East of Eden",
            "region": "Dawn of Creation & Ancient Near East",
            "era": "Beginning of Time · Six Days of Creation & First Shabbat",
            "time_of_day": "'And there was evening and there was morning' — Jewish days always climb from darkness into light!",
        },
        "patterns": [
            "🔁 Speech Creates Worlds: God creates with Ten Utterances — our words likewise build or break worlds every day.",
            "🔁 'Where Are You?' (Ayekah): God's first question to humanity is an eternal call to honesty and self-awareness.",
            "🔁 'Am I My Brother's Keeper?': Torah answers Cain's question with a resounding YES — mutual care defines civilization.",
        ],
    },
    "noach": {
        "title": "Parashat Noach — The Ark, Dove & Rainbow Covenant",
        "he_title": "פרשת נח · התיבה, היונה והקשת",
        "art": "/art/noah-rainbow.jpg",
        "protagonist": {
            "name": "Noah (Noach)", "he": "נֹחַ", "emoji": "⛵", "tag": "⭐ Protagonist",
            "intro": "A righteous steward who patiently builds an Ark in dry weather to preserve life and begin humanity anew.",
        },
        "antagonist": {
            "name": "Lawlessness & Tower of Babel", "he": "חָמָס וּמִגְדַּל בָּבֶל", "emoji": "🌊", "tag": "⚡ Antagonist / Crisis",
            "intro": "A corrupt society filled with violence (Chamas), followed by Babel's uniform empire that valued bricks over human lives.",
        },
        "angels_and_allies": [
            {"name": "The Returning Dove", "he": "הַיּוֹנָה וַעֲלֵה הַזַּיִת", "emoji": "🕊", "kind": "ally", "tag": "💛 Messenger of Peace", "intro": "Brings back a fresh olive leaf in its beak — choosing a small free gift from God over gilded captivity."},
            {"name": "Noah's Family & Creation", "he": "שֵׁם, חָם וְיֶפֶת", "emoji": "🌈", "kind": "ally", "tag": "💛 Stewards", "intro": "Working tirelessly day and night inside the Ark feeding every creature — the Midrash calls it a year-long marathon of Chesed!"},
        ],
        "setting": {
            "area": "The Ark → Mountains of Ararat → Valley of Shinar (Babel)",
            "region": "Mesopotamia & Armenian Highlands",
            "era": "Ten Generations After Creation",
            "time_of_day": "40 days of rain clearing into sunlit clouds crowned by the very first Rainbow!",
        },
        "patterns": [
            "🔁 Tevah = Ark & Word: In Hebrew 'Tevah' means both Ark and Word — honest, calm words shelter us through life's floods.",
            "🔁 Upward-Pointing Bow (Keshet): God turns the hunter's bow away from earth as an eternal universal covenant of peace.",
            "🔁 Unity vs. Uniformity: Babel forced everyone to speak identically; Torah celebrates diverse nations united in ethics.",
        ],
    },
    "lech-lecha": {
        "title": "Parashat Lech-Lecha — Open Tents & Starlit Promise",
        "he_title": "פרשת לך־לך · אברהם, שרה וכוכבי השמים",
        "art": "/art/abraham-stars.jpg",
        "protagonist": {
            "name": "Abraham & Sarah", "he": "אַבְרָהָם וְשָׂרָה", "emoji": "⛺", "tag": "⭐ Protagonists",
            "intro": "Spiritual pioneers who leave everything familiar to journey toward Canaan and bring ethical monotheism to the world.",
        },
        "antagonist": {
            "name": "Four Empires & Comfort Zone", "he": "אַרְבַּעַת הַמְּלָכִים", "emoji": "⚔️", "tag": "⚡ Antagonist / Test",
            "intro": "Regional warlords who capture Lot, famine in Canaan, and the inner fear of leaving home without a map.",
        },
        "angels_and_allies": [
            {"name": "Melchizedek of Salem", "he": "מַלְכִּי־צֶדֶק", "emoji": "🍞", "kind": "ally", "tag": "💛 Ally & Priest-King", "intro": "Ancient King of Jerusalem who greets Abraham with bread, wine, and blessing after Lot's rescue."},
            {"name": "Covenant Messengers", "he": "מַלְאַךְ ה׳", "emoji": "✨", "kind": "angel", "tag": "✨ Angel", "intro": "Comforts Hagar at the desert spring ('Be'er Lachai Ro'i') — proving God hears every lonely voice."},
        ],
        "setting": {
            "area": "Ur → Haran → Shechem → Beit El → Hebron (Oaks of Mamre)",
            "region": "Mesopotamia to the Hill Country of Canaan",
            "era": "Dawn of the Patriarchs · c. 1800 BCE",
            "time_of_day": "Clear desert starlight — 'Look up at the heavens and count the stars!' (Genesis 15:5)",
        },
        "patterns": [
            "🔁 Lech Lecha ('Go to Yourself'): Stepping outside your comfort zone is how you discover who you truly are.",
            "🔁 Generosity Over Plunder: Abraham refuses war spoils ('not even a thread or sandal strap') to keep his integrity spotless.",
            "🔁 Name Expansion Pattern: Abram & Sarai receive the letter 'Hei' (ה) — growing from local leaders into blessing for all nations.",
        ],
    },
    "vayera": {
        "title": "Parashat Vayera — Open Tent Hospitality & Mount Moriah",
        "he_title": "פרשת וירא · הכנסת אורחים ועקדת יצחק",
        "art": "/art/abraham-stars.jpg",
        "protagonist": {
            "name": "Abraham, Sarah & Isaac", "he": "אַבְרָהָם, שָׂרָה וְיִצְחָק", "emoji": "⛺", "tag": "⭐ Protagonists",
            "intro": "Modeling boundless hospitality in the midday heat, arguing boldly for justice in Sodom, and answering 'Hineni' at Moriah.",
        },
        "antagonist": {
            "name": "Cruelty of Sodom & Ultimate Test", "he": "סְדוֹם וְהַנִּסָּיוֹן", "emoji": "🔥", "tag": "⚡ Foil / Test",
            "intro": "Sodom represents a wealthy city that outlawed kindness to strangers — the exact opposite of Abraham's four-door tent.",
        },
        "angels_and_allies": [
            {"name": "The Three Angels (Michael, Gabriel, Raphael)", "he": "שְׁלֹשֶׁת הַמַּלְאָכִים", "emoji": "✨", "kind": "angel", "tag": "✨ Three Angels", "intro": "Arrive disguised as dusty travelers — each carrying one sacred mission: healing Abraham, announcing Isaac, and rescuing Lot."},
            {"name": "Angel of Mount Moriah", "he": "מַלְאַךְ ה׳ מִן־הַשָּׁמַיִם", "emoji": "🐏", "kind": "angel", "tag": "✨ Angel", "intro": "Calls 'Abraham, Abraham! Do not harm the boy!' — forever affirming the sanctity of human life."},
        ],
        "setting": {
            "area": "Oaks of Mamre (Hebron) → Plains of Sodom → Beersheba → Mount Moriah (Jerusalem)",
            "region": "Judean Hills & Dead Sea Valley",
            "era": "Patriarchal Era · c. 1775 BCE",
            "time_of_day": "Blazing noon heat at Mamre → early dawn rising for the 3-day walk to Mount Moriah.",
        },
        "patterns": [
            "🔁 Hospitality > Prophecy: Abraham asks God to wait so he can welcome three dusty strangers (Shabbat 127a)!",
            "🔁 Speaking Truth to Power: 'Shall the Judge of all the earth not do justice?' — Jewish faith treasures moral courage.",
            "🔁 'Hineni' (Here I Am): Total, undivided presence at life's defining crossroads.",
        ],
    },
    "vayeshev": {
        "title": "Parashat Vayeshev — Dreams, Coat of Colors & Integrity in the Pit",
        "he_title": "פרשת וישב · חלומות יוסף וגבורת יהודה",
        "art": "/art/joseph-egypt.jpg",
        "protagonist": {
            "name": "Joseph (Yosef HaTzaddik)", "he": "יוֹסֵף הַצַּדִּיק", "emoji": "👑", "tag": "⭐ Protagonist",
            "intro": "A 17-year-old dreamer betrayed into slavery and prison — refuses to surrender his integrity, kindness, or hope.",
        },
        "antagonist": {
            "name": "Jealousy & False Accusation", "he": "קִנְאָה וְעֲלִילַת שָׁוְא", "emoji": "⛓", "tag": "⚡ Antagonist / Crisis",
            "intro": "Brotherhood fractured by favoritism, followed by Potiphar's wife's false accusation that casts Joseph into an Egyptian dungeon.",
        },
        "angels_and_allies": [
            {"name": "The Mysterious Man in the Field", "he": "וַיִּמְצָאֵהוּ אִישׁ", "emoji": "✨", "kind": "angel", "tag": "✨ Angel Gabriel", "intro": "Rashi (Gen. 37:15) identifies the stranger guiding lost Joseph toward Dothan as the Angel Gabriel setting history in motion!"},
            {"name": "Reuben & Tamar", "he": "רְאוּבֵן וְתָמָר", "emoji": "💛", "kind": "ally", "tag": "💛 Voices of Conscience", "intro": "Reuben secretly tries to rescue Joseph from the pit; Tamar's dignified courage sparks Judah's historic confession ('She is more righteous than I')."},
        ],
        "setting": {
            "area": "Hebron → Shechem & Dothan → Caravan Road → Potiphar's Estate & Prison in Egypt",
            "region": "Canaan to Nile Delta, Ancient Egypt",
            "era": "Late Patriarchal Era · c. 1680 BCE (17-year-old Joseph)",
            "time_of_day": "Moonlit dreams of sheaves and eleven stars → shadowed dungeon where Joseph notices two sad faces.",
        },
        "patterns": [
            "🔁 Garment Motif: Joseph's striped coat and abandoned cloak — outer clothes can be torn away, never inner character.",
            "🔁 Notice Other People's Pain: Even inside prison, Joseph asks the cupbearer & baker 'Why do your faces look sad today?'",
            "🔁 Hidden Descent Before Ascent: Every pit in Joseph's journey becomes the stepping-stone to saving millions.",
        ],
    },
    "miketz": {
        "title": "Parashat Miketz — From Dungeon to Palace & Chanukah Light",
        "he_title": "פרשת מקץ · חלומות פרעה וגאולת הרעב",
        "art": "/art/joseph-egypt.jpg",
        "protagonist": {
            "name": "Joseph (Viceroy of Egypt)", "he": "יוֹסֵף הַמַּשְׁבִּיר", "emoji": "👑", "tag": "⭐ Protagonist",
            "intro": "Rises in a single morning from forgotten prisoner to Egypt's chief strategist, preparing granaries to save the entire region from famine.",
        },
        "antagonist": {
            "name": "Seven Years of Famine & Unhealed Guilt", "he": "שֶׁבַע שְׁנֵי הָרָעָב", "emoji": "🌾", "tag": "⚡ Crisis / Test",
            "intro": "A devastating regional famine collides with 22 years of unresolved brotherly betrayal when Joseph's brothers arrive for grain.",
        },
        "angels_and_allies": [
            {"name": "Benjamin & Judah", "he": "בִּנְיָמִין וִיהוּדָה", "emoji": "🛡", "kind": "ally", "tag": "💛 Brothers Tested", "intro": "Judah guarantees Benjamin's safety with his own life — setting up the greatest test of genuine Teshuvah in Torah."},
            {"name": "Chanukah Miracle Light", "he": "נֵר חֲנוּכָּה", "emoji": "🕯", "kind": "angel", "tag": "✨ Seasonal Light", "intro": "Miketz is almost always read on Chanukah — celebrating light emerging suddenly out of the darkest winter night!"},
        ],
        "setting": {
            "area": "Nile Riverbank → Pharaoh's Throne Room → Royal Granaries of Egypt",
            "region": "Memphis / Nile Delta, Egypt",
            "era": "Two Full Years After the Cupbearer's Release (Joseph Age 30)",
            "time_of_day": "Pharaoh's restless pre-dawn dreams → rapid morning transformation from dungeon to royal chariot!",
        },
        "patterns": [
            "🔁 Humility at the Summit: Joseph tells Pharaoh 'It is NOT in me — God will give Pharaoh an answer of peace!'",
            "🔁 Prepare in Plenty for Scarcity: Save 20% during the seven fat years — the Torah's timeless blueprint for wise stewardship.",
            "🔁 Naming Children with Gratitude: Menashe (healing pain) & Ephraim (flourishing even in the land of affliction).",
        ],
    },
    "vayigash": {
        "title": "Parashat Vayigash — Judah's Courage & 'I Am Joseph!'",
        "he_title": "פרשת ויגש · גבורת יהודה ואני יוסף",
        "art": "/art/joseph-egypt.jpg",
        "protagonist": {
            "name": "Judah & Joseph", "he": "יְהוּדָה וְיוֹסֵף", "emoji": "🤝", "tag": "⭐ Co-Protagonists",
            "intro": "Judah offers himself in place of Benjamin — proving true repentance — and Joseph weeps aloud: 'I am Joseph! Is my father still alive?'",
        },
        "antagonist": {
            "name": "Past Betrayal & Fear of Revenge", "he": "פַּחַד הַנְּקָמָה", "emoji": "💔", "tag": "⚡ Emotional Conflict",
            "intro": "The brothers stand speechless in shock, fearing Egypt's ruler will repay their cruelty — until Joseph disarms fear with love.",
        },
        "angels_and_allies": [
            {"name": "Jacob (Israel) & Serach bat Asher", "he": "יַעֲקֹב וְסֶרַח בַּת אָשֵׁר", "emoji": "🎵", "kind": "ally", "tag": "💛 Gentle Messengers", "intro": "Midrash tells how young Serach gently played her harp singing 'Joseph lives!' so Jacob's heart wouldn't be overwhelmed with shock."},
            {"name": "Divine Providence at Beersheba", "he": "מַרְאוֹת הַלַּיְלָה", "emoji": "✨", "kind": "angel", "tag": "✨ Night Vision", "intro": "God reassures aging Jacob: 'Do not fear going down to Egypt — I Myself will go down with you and bring you up again.'"},
        ],
        "setting": {
            "area": "Pharaoh's Palace → Beersheba → Land of Goshen (Nile Delta)",
            "region": "Canaan to Goshen, Egypt",
            "era": "Year 2 of the Great Famine · Family Reunion After 22 Years",
            "time_of_day": "Electric palace courtroom confrontation melting into tears of reconciliation and reunion!",
        },
        "patterns": [
            "🔁 True Teshuvah (Maimonides's Benchmark): Facing the exact same temptation twice — and choosing loyalty and sacrifice.",
            "🔁 Forgiveness Reframes History: 'Do not blame yourselves — God sent me ahead to preserve life!' (Genesis 45:5)",
            "🔁 Wagons ('Agalot') Secret Code: Joseph sends wagons echoing his last Torah study with Jacob before they parted!",
        ],
    },
    "shemot": {
        "title": "Parashat Shemot — Five Brave Women & The Burning Bush",
        "he_title": "פרשת שמות · גבורת הנשים והסנה הבוער",
        "art": "/art/burning-bush.jpg",
        "protagonist": {
            "name": "Moses (Moshe Rabbeinu)", "he": "מֹשֶׁה רַבֵּינוּ", "emoji": "🌿", "tag": "⭐ Protagonist",
            "intro": "Raised in Pharaoh's palace yet steps out to see his people's pain — notices a humble burning bush and reluctantly accepts history's greatest mission.",
        },
        "antagonist": {
            "name": "Pharaoh & Systemic Slavery", "he": "פַּרְעֹה מֶלֶךְ מִצְרַיִם", "emoji": "⛓", "tag": "⚡ Antagonist",
            "intro": "A tyrannical ruler who forgets Joseph's kindness, enslaves the Israelites, and decrees murder against newborn sons.",
        },
        "angels_and_allies": [
            {"name": "Five Heroines of the Exodus", "he": "שִׁפְרָה, פּוּעָה, יוֹכֶבֶד, מִרְיָם וּבַתְיָה", "emoji": "💛", "kind": "ally", "tag": "💛 Five Brave Women", "intro": "Shifrah & Puah (civil disobedience!), Yocheved, Miriam, and Pharaoh's own daughter Batyah launch the Exodus before Moses says one word!"},
            {"name": "Angel in the Flame of the Bush", "he": "מַלְאַךְ ה׳ בְּלַבַּת־אֵשׁ", "emoji": "🔥", "kind": "angel", "tag": "✨ Angel of Fire", "intro": "Blazes inside a lowly desert thornbush without consuming it — proving God stands beside the humble and persecuted."},
        ],
        "setting": {
            "area": "Nile River Reeds → Royal Palace → Wells of Midian → Mount Horeb (Sinai)",
            "region": "Lower Egypt to Sinai Peninsula",
            "era": "Dawn of the Exodus · c. 1313 BCE",
            "time_of_day": "Quiet afternoon tending sheep in the wilderness — broken by a blazing, unconsumed golden flame!",
        },
        "patterns": [
            "🔁 Turning Aside to Notice: God waits to speak until Moses pauses his routine and 'turns aside to see' (Ex. 3:4).",
            "🔁 Humility Qualifies a Leader: Moses asks 'Who am I?' — and Midrash says God chose him because he chased one thirsty lost lamb!",
            "🔁 Aaron's Joyful Heart: God assures Moses 'Your brother Aaron will see you and rejoice in his heart' — zero jealousy!",
        ],
    },
    "bo": {
        "title": "Parashat Bo — Midnight Redemption & The Very First Mitzvah",
        "he_title": "פרשת בא · יציאת מצרים והחודש הזה לכם",
        "art": "/art/exodus-sea.jpg",
        "protagonist": {
            "name": "Moses, Aaron & Israel", "he": "מֹשֶׁה, אַהֲרֹן וְיִשְׂרָאֵל", "emoji": "🌙", "tag": "⭐ Protagonists",
            "intro": "Standing fearless before Pharaoh, marking their doorposts in unity, and marching out of centuries of bondage into freedom.",
        },
        "antagonist": {
            "name": "Pharaoh's Stubborn Heart", "he": "פַּרְעֹה וְלִבּוֹ הַכָּבֵד", "emoji": "🌑", "tag": "⚡ Antagonist",
            "intro": "Clings to power through locusts and three days of palpable darkness until midnight shatters Egyptian tyranny forever.",
        },
        "angels_and_allies": [
            {"name": "The New Moon (Rosh Chodesh)", "he": "הַחֹדֶשׁ הַזֶּה לָכֶם", "emoji": "🌙", "kind": "angel", "tag": "✨ First Mitzvah", "intro": "Freedom begins by owning your TIME — God hands the lunar calendar to the Jewish people before they even leave Egypt!"},
            {"name": "The Questioning Child", "he": "וְהָיָה כִּי־יִשְׁאָלְךָ בִנְךָ", "emoji": "💛", "kind": "ally", "tag": "💛 Future Generations", "intro": "Three times in Bo, Torah commands: when your child asks 'What does this mean?' — pass the story of freedom forward with warmth!"},
        ],
        "setting": {
            "area": "Goshen Homes → Pharaoh's Throne → Rameses to Sukkot",
            "region": "Eastern Nile Delta, Egypt",
            "era": "14–15 Nisan · The Night of the First Passover Seder",
            "time_of_day": "Three days of darkness → Midnight Redemption → Marching out in radiant morning daylight!",
        },
        "patterns": [
            "🔁 Slaves Don't Own Time — Free People Do: That's why sanctifying the New Moon is the very first national mitzvah!",
            "🔁 Questions Keep Freedom Alive: The Passover Seder begins with a child asking questions, not an adult lecturing.",
            "🔁 Light in Dwellings: Even during the plague of darkness, 'all the Israelites had light in their homes' — inner warmth defeats gloom.",
        ],
    },
    "beshalach": {
        "title": "Parashat Beshalach — Splitting the Sea & Miriam's Song",
        "he_title": "פרשת בשלח · קריעת ים סוף ושירת הים",
        "art": "/art/exodus-sea.jpg",
        "protagonist": {
            "name": "Moses, Miriam & Nachshon", "he": "מֹשֶׁה, מִרְיָם וְנַחְשׁוֹן", "emoji": "🌊", "tag": "⭐ Protagonists",
            "intro": "Facing water ahead and chariots behind — Nachshon wades in, Moses lifts his staff, and Miriam leads the nation in joyous timbrel song!",
        },
        "antagonist": {
            "name": "Pharaoh's 600 Chariots & Amalek", "he": "חֵיל פַּרְעֹה וַעֲמָלֵק", "emoji": "⚔️", "tag": "⚡ Antagonists",
            "intro": "Egypt's elite cavalry pursuing at the sea, followed by Amalek attacking the weary stragglers at the back of the camp.",
        },
        "angels_and_allies": [
            {"name": "Angel & Pillars of Cloud and Fire", "he": "מַלְאַךְ הָאֱלֹהִים וְעַמּוּד הָאֵשׁ", "emoji": "✨", "kind": "angel", "tag": "✨ Guiding Angel", "intro": "Moves behind Israel all night between the two camps — shining warm light for Israel while shielding them from harm."},
            {"name": "Miriam's Timbrels & Daily Manna", "he": "תֹּף מִרְיָם וְהַמָּן", "emoji": "🥁", "kind": "ally", "tag": "💛 Hope & Sustenance", "intro": "Miriam packed musical instruments BEFORE leaving Egypt, and Manna falls fresh every morning — with a double portion for Shabbat!"},
        ],
        "setting": {
            "area": "Sea of Reeds (Yam Suf) → Marah → Elim (12 Springs, 70 Palms) → Rephidim",
            "region": "Sinai Wilderness",
            "era": "7th Day After Exodus · First Month in Freedom",
            "time_of_day": "All-night east wind parting the waters → triumphant golden sunrise Song of the Sea!",
        },
        "patterns": [
            "🔁 Action Unlocks the Miracle: 'Speak to Israel and tell them to GO FORWARD!' — the sea splits only after Nachshon steps in.",
            "🔁 Compassion Even for Adversaries: Midrash says God quieted the angels' song: 'My handiwork is drowning in the sea — and you sing?'",
            "🔁 Pack Your Tambourine Early: Miriam teaches living with faithful optimism before the breakthrough arrives.",
        ],
    },
    "yitro": {
        "title": "Parashat Yitro — Jethro's Advice & Thunder at Mount Sinai",
        "he_title": "פרשת יתרו · מתן תורה ועשרת הדברות",
        "art": "/art/sinai-tablets.jpg",
        "protagonist": {
            "name": "Moses & Israel 'As One Heart'", "he": "מֹשֶׁה וְיִשְׂרָאֵל כְּאִישׁ אֶחָד", "emoji": "📜", "tag": "⭐ Protagonists",
            "intro": "Two million newly freed people camp beneath Mount Sinai 'like one person with one heart' to receive the Ten Commandments.",
        },
        "antagonist": {
            "name": "Burnout & Division", "he": "שְׁחִיקָה וּפֵרוּד", "emoji": "⚡", "tag": "⚡ Challenge Overcome",
            "intro": "Moses tries to judge every single dispute alone from morning till night — until Jethro teaches him to delegate and build leaders.",
        },
        "angels_and_allies": [
            {"name": "Jethro (Yitro) — Wise Mentor", "he": "יִתְרוֹ חֹתֵן מֹשֶׁה", "emoji": "💛", "kind": "ally", "tag": "💛 Wise Ally", "intro": "Moses's Midianite father-in-law hears of the Exodus, comes to join Israel, and designs the world's first independent judiciary!"},
            {"name": "Heavenly Shofar & Sinai Radiance", "he": "קוֹל שׁוֹפָר חָזָק מְאֹד", "emoji": "✨", "kind": "angel", "tag": "✨ Sinai Revelation", "intro": "Midrash says at Sinai the entire world fell completely silent — no bird chirped, no wave crashed — so every soul could hear clearly."},
        ],
        "setting": {
            "area": "Wilderness of Sinai · Base of Mount Sinai",
            "region": "Southern Sinai Desert (Ownerless Land Belonging to All)",
            "era": "6 Sivan · 50 Days After the Exodus (First Shavuot)",
            "time_of_day": "Third morning at daybreak — lightning, rising Shofar blast, and the Two Paired Tablets!",
        },
        "patterns": [
            "🔁 Unity Before Revelation: Torah could ONLY be given when Israel stopped quarreling and stood 'as one person with one heart.'",
            "🔁 Two Paired Tablets: Duties to God (1–5) sit directly across from duties to people (6–10) — faith and ethics are inseparable.",
            "🔁 Open-Minded Leadership: The entire Sinai Parashah is named after Jethro — proving great leaders welcome wise advice from everyone!",
        ],
    },
    "shelach": {
        "title": "Parashat Shelach — Twelve Scouts, Caleb's Courage & Tzitzit",
        "he_title": "פרשת שלח · יהושע, כלב וציצית",
        "art": "/art/promised-land.jpg",
        "protagonist": {
            "name": "Caleb & Joshua", "he": "כָּלֵב וִיהוֹשֻׁעַ", "emoji": "🍇", "tag": "⭐ Protagonists",
            "intro": "Standing calm against panic and herd mentality: 'The land is exceedingly good — we can surely go up and succeed!'",
        },
        "antagonist": {
            "name": "The 'Grasshopper Mindset'", "he": "רוּחַ הַיֵּאוּשׁ וְהַפַּחַד", "emoji": "🦗", "tag": "⚡ Antagonist / Mindset",
            "intro": "Ten frightened scouts project their own self-doubt outward: 'We looked like grasshoppers in our own eyes, and so we looked to them!'",
        },
        "angels_and_allies": [
            {"name": "Valley of Eshcol Fruit", "he": "אֶשְׁכּוֹל עֲנָבִים וְרִמּוֹנִים", "emoji": "🍇", "kind": "ally", "tag": "💛 Living Proof", "intro": "Giant clusters of grapes, pomegranates, and figs carried back on a wooden pole — proof of the Promised Land's abundance."},
            {"name": "Thread of Tekhelet (Tzitzit)", "he": "פְּתִיל תְּכֵלֶת", "emoji": "✨", "kind": "angel", "tag": "✨ Visual Compass", "intro": "Sky-blue fringes on garment corners remind us to lift our eyes from fear toward heaven and all 613 Mitzvot!"},
        ],
        "setting": {
            "area": "Kadesh-Barnea → Hebron & Valley of Eshcol → Wilderness of Paran",
            "region": "Negev Border & Judean Vineyards",
            "era": "Second Year After the Exodus (40-Day Mission)",
            "time_of_day": "Golden late-summer grape harvest — overshadowed by a night of needless weeping (9 Av).",
        },
        "patterns": [
            "🔁 Self-Image Shapes Reality: 'We were grasshoppers in OUR OWN eyes' — how you view yourself determines how you meet giants.",
            "🔁 A Different Spirit (Ruach Acheret): Courage to disagree respectfully with a panicked majority is a supreme Torah virtue.",
            "🔁 Habit Design (Tzitzit): Put visible reminders of your highest values right in front of your eyes every morning.",
        ],
    },
    "default": {
        "title": "Torah Story Cast, Angels, Setting & Patterns",
        "he_title": "דמויות, מלאכים, מקומות ודפוסים בתורה",
        "art": "/art/sacred-symbols.jpg",
        "protagonist": {
            "name": "The Seeker of Covenant", "he": "גִּבּוֹר הַפָּרָשָׁה", "emoji": "⭐", "tag": "⭐ Protagonist",
            "intro": "Ordinary, deeply human figures — shepherds, sisters, dreamers — who answer 'Hineni' (Here I am) when history calls.",
        },
        "antagonist": {
            "name": "Fear, Injustice & Empire", "he": "הַמִּכְשׁוֹל וְהַנִּסָּיוֹן", "emoji": "⚡", "tag": "⚡ Antagonist / Test",
            "intro": "Whether Pharaoh, Laban, Goliath, or inner self-doubt, every obstacle in Torah exists to forge courage and clarity.",
        },
        "angels_and_allies": [
            {"name": "Malachim (Angels)", "he": "מַלְאֲכֵי הַשָּׁרֵת", "emoji": "✨", "kind": "angel", "tag": "✨ Angels", "intro": "In Hebrew 'Malach' means Messenger — appearing at crossroads, burning bushes, and ladders to guide and protect."},
            {"name": "Quiet Friends & Allies", "he": "רֵעִים וְשֻׁתָּפִים", "emoji": "💛", "kind": "ally", "tag": "💛 Allies", "intro": "Aaron beside Moses, Ruth beside Naomi, Jonathan beside David, Mordechai beside Esther — nobody walks alone in Torah!"},
        ],
        "setting": {
            "area": "Fertile Crescent · Land of Israel, Egypt, Sinai Wilderness & Jerusalem",
            "region": "Crossroads of the Ancient Near East",
            "era": "Biblical Timeline · c. 1800 BCE – 450 BCE",
            "time_of_day": "Torah days begin at Sunset and climb toward Dawn — light always emerges out of darkness.",
        },
        "patterns": [
            "🔁 Rule of Three Pattern: Key Torah moments unfold in threes (3 visits, 3 preparations, 3 Patriarchs) to mark lasting truth.",
            "🔁 Unexpected Hero Pattern: Younger siblings, humble shepherds, and quiet helpers consistently change history.",
            "🔁 Exile → Awakening → Return: Every journey away from home deepens who we become when we return.",
        ],
    },
}

VERSE_CAST_MATCHERS = [
    ("Jacob", "🏕 Jacob", "protagonist", ["jacob", "israel", "ya'akov"]),
    ("Esau", "⚔️ Esau", "antagonist", ["esau", "seir", "edom"]),
    ("Angels", "✨ Angels", "angel", ["angel", "messenger", "mahanaim", "host of god", "camp of god", "cherub"]),
    ("Rachel", "💛 Rachel", "ally", ["rachel"]),
    ("Leah", "💛 Leah", "ally", ["leah"]),
    ("Laban", "🎭 Laban", "antagonist", ["laban"]),
    ("Joseph", "👑 Joseph", "protagonist", ["joseph"]),
    ("Judah", "🛡 Judah", "ally", ["judah"]),
    ("Benjamin", "💛 Benjamin", "ally", ["benjamin"]),
    ("Potiphar", "⛓ Potiphar", "antagonist", ["potiphar"]),
    ("Moses", "🌿 Moses", "protagonist", ["moses"]),
    ("Aaron", "🕯 Aaron", "ally", ["aaron"]),
    ("Miriam", "🥁 Miriam", "ally", ["miriam"]),
    ("Jethro", "💛 Jethro", "ally", ["jethro", "yitro"]),
    ("Pharaoh", "⚡ Pharaoh", "antagonist", ["pharaoh"]),
    ("Joshua", "🧭 Joshua", "protagonist", ["joshua"]),
    ("Caleb", "🍇 Caleb", "ally", ["caleb"]),
    ("Noah", "⛵ Noah", "protagonist", ["noah"]),
    ("Abraham", "⛺ Abraham", "protagonist", ["abraham", "abram"]),
    ("Sarah", "💛 Sarah", "ally", ["sarah", "sarai"]),
    ("Isaac", "🌿 Isaac", "protagonist", ["isaac"]),
    ("Rebecca", "💛 Rebecca", "ally", ["rebecca", "rebekah"]),
    ("David", "🎵 David", "protagonist", ["david"]),
    ("Solomon", "🏛 Solomon", "protagonist", ["solomon"]),
    ("Elijah", "⛰ Elijah", "protagonist", ["elijah"]),
    ("Esther", "👑 Esther", "protagonist", ["esther", "hadassah"]),
    ("Mordechai", "📜 Mordechai", "ally", ["mordecai", "mordechai"]),
    ("Ruth", "🌾 Ruth", "protagonist", ["ruth"]),
]


def detect_verse_cast(text: str) -> list:
    low = " " + str(text or "").lower() + " "
    found = []
    for _key, label, role, kws in VERSE_CAST_MATCHERS:
        if any(f" {kw}" in low or f"{kw}s" in low or f"{kw}'" in low for kw in kws):
            found.append({"label": label, "role": role})
        if len(found) >= 3:
            break
    return found


def get_story_anatomy(parasha_slug: str = "") -> dict:
    key = (parasha_slug or "").lower().replace(" ", "-")
    return STORY_ANATOMY.get(key) or STORY_ANATOMY["default"]


def get_handsfree_show_extras(parasha_slug: str = "") -> dict:
    slug = (parasha_slug or "").lower()
    # Prioritize quizzes & animated character scenes matching THIS week's Parashah first!
    p_quizzes = [q for q in QUIZ_CARDS if slug and slug in q.get("parashot", [])]
    other_quizzes = [q for q in QUIZ_CARDS if q not in p_quizzes]
    quizzes = (p_quizzes + other_quizzes)[:12]

    p_scenes = [s for s in CHARACTER_SCENES if slug and slug in s.get("parashot", [])]
    other_scenes = [s for s in CHARACTER_SCENES if s not in p_scenes]
    scenes = (p_scenes + other_scenes)[:6]

    return {
        "quizzes": quizzes,
        "character_scenes": scenes,
        "popups": POPUP_INSIGHTS,
        "featured_symbols": SYMBOLS[:6],
        "hebrew_words": HEBREW_WORDS[:8],
        "story_anatomy": get_story_anatomy(slug),
    }


ALL_ILLUMINATED_ARTS = [
    "/art/jacobs-ladder.jpg",
    "/art/abraham-stars.jpg",
    "/art/burning-bush.jpg",
    "/art/exodus-sea.jpg",
    "/art/sinai-tablets.jpg",
    "/art/jerusalem-scroll.jpg",
    "/art/creation-shabbat.jpg",
    "/art/noah-rainbow.jpg",
    "/art/joseph-egypt.jpg",
    "/art/promised-land.jpg",
    "/art/ruth-harvest.jpg",
    "/art/david-harp.jpg",
    "/art/solomon-temple.jpg",
    "/art/elijah-horeb.jpg",
    "/art/esther-shushan.jpg",
    "/art/sacred-symbols.jpg",
    "/art/jacob-angel-dawn.jpg",
    "/art/jacob-esau-reunion.jpg",
    "/art/chanukah-menorah.jpg",
    "/art/shabbat-table-candles.jpg",
    "/art/mishkan-tabernacle.jpg",
    "/art/akedah-moriah.jpg",
    "/art/jonah-sea.jpg",
    "/art/rachel-well-haran.jpg",
    "/art/jacob-camp-night.jpg",
    "/art/esau-riders-horizon.jpg",
    "/art/jacob-gifts-caravan.jpg",
    "/art/bethel-altar-stones.jpg",
    "/art/rachel-road-bethlehem.jpg",
    "/art/joseph-coat-shechem.jpg",
    "/art/passover-seder-table.jpg",
    "/art/sukkot-arba-minim.jpg",
    "/art/shechem-valley-gates.jpg",
    "/art/hebron-oaks-mamre.jpg",
    "/art/jordan-valley-dawn.jpg",
    "/art/canaan-olive-groves.jpg",
    "/art/samson-wheat-fields.jpg",
    "/art/psalms-harp-jerusalem.jpg",
    "/art/daniel-babylon-window.jpg",
    "/art/nehemiah-walls-dawn.jpg",
    "/art/shavuot-bikkurim-basket.jpg",
    "/art/rosh-hashanah-shofar.jpg",
    "/art/yom-kippur-white-ark.jpg",
    "/art/havdalah-braided-candle.jpg",
    "/art/torah-scribe-sofer.jpg",
    "/art/galilee-kinneret-stars.jpg",
    "/art/negev-desert-pillars.jpg",
    "/art/jerusalem-western-wall-dawn.jpg",
    "/art/vayeshev-sheaves-stars.jpg",
    "/art/joseph-pit-caravan.jpg",
    "/art/joseph-silver-coins-midianites.jpg",
    "/art/jacob-torn-coat-hebron.jpg",
    "/art/judah-tamar-signet-staff.jpg",
    "/art/potiphar-house-integrity.jpg",
    "/art/joseph-prison-dreams.jpg",
    "/art/pharaoh-nile-grain-dreams.jpg",
    "/art/joseph-granaries-famine.jpg",
    "/art/joseph-brothers-grain-sacks.jpg",
    "/art/benjamin-silver-goblet-sack.jpg",
    "/art/judah-pleads-before-joseph.jpg",
    "/art/joseph-reveals-ani-yosef.jpg",
    "/art/pharaoh-wagons-jacob-hebron.jpg",
    "/art/vayigash-seventy-souls-beersheba-egypt.jpg",
    "/art/jacob-joseph-reunion-goshen.jpg",
    "/art/vayigash-jacob-blessing-pharaoh-nile.jpg",
    "/art/jacob-blessing-ephraim-menashe.jpg",
    "/art/jacob-blessing-twelve-tribes.jpg",
    "/art/vayechi-issachar-zebulun-ben-porat-yosef.jpg",
    "/art/vayechi-joseph-comforts-brothers-forgiveness.jpg",
    "/art/hebron-machpelah-procession.jpg",
    "/art/vayechi-joseph-pakod-yifkod-chazak.jpg",
    "/art/egypt-bondage-pithom-ramses.jpg",
    "/art/moses-basket-nile-reeds.jpg",
    "/art/moses-staff-serpent-horeb.jpg",
    "/art/shemot-moses-aaron-reunion-horeb.jpg",
    "/art/moses-aaron-before-pharaoh.jpg",
    "/art/vaera-four-expressions-redemption.jpg",
    "/art/vaera-nile-waters-blood.jpg",
    "/art/vaera-goshen-light-distinction.jpg",
    "/art/vaera-hail-fire-ice-egypt.jpg",
    "/art/bo-darkness-light-goshen.jpg",
    "/art/bo-kiddush-hachodesh-new-moon.jpg",
    "/art/bo-exodus-egypt-dawn.jpg",
    "/art/bo-vehigadeta-levincha-tefillin-heritage.jpg",
    "/art/beshalach-song-of-the-sea.jpg",
    "/art/beshalach-elim-twelve-springs-seventy-palms.jpg",
    "/art/beshalach-manna-wilderness-dawn.jpg",
    "/art/beshalach-water-from-rock-horeb.jpg",
    "/art/yitro-jethro-moses-reunion-meal.jpg",
    "/art/yitro-counsel-judges-tents.jpg",
    "/art/yitro-kingdom-of-priests-eagles-wings.jpg",
    "/art/yitro-encampment-mount-sinai.jpg",
    "/art/yitro-matan-torah-sinai-shofar.jpg",
    "/art/mishpatim-shulchan-aruch-dignity-table.jpg",
    "/art/mishpatim-city-gate-healing-safeguard.jpg",
    "/art/mishpatim-faithful-guardian-stewardship.jpg",
    "/art/mishpatim-compassion-cloak-sunset.jpg",
    "/art/mishpatim-helping-burdened-donkey.jpg",
    "/art/mishpatim-shemittah-shalosh-regalim-bikkurim.jpg",
    "/art/mishpatim-naaseh-venishma-covenant-sinai.jpg",
    "/art/terumah-willing-heart-gifts.jpg",
    "/art/terumah-golden-ark-shulchan.jpg",
    "/art/terumah-seven-branch-menorah.jpg",
    "/art/terumah-courtyard-altar-linen-hangings.jpg",
    "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg",
    "/art/tetzaveh-choshen-breastplate-vestments.jpg",
    "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
    "/art/ki-tisa-half-shekel-equal-unity.jpg",
    "/art/ki-tisa-copper-laver-mirrors.jpg",
    "/art/ki-tisa-ohel-moed-seekers-joshua.jpg",
    "/art/ki-tisa-second-tablets-thirteen-attributes.jpg",
    "/art/vayakhel-wise-hearted-artisans-weaving.jpg",
    "/art/pekudei-mishkan-accounting-moses-blessing.jpg",
    "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",
    "/art/vayikra-humble-call-ohel-moed.jpg",
    "/art/vayikra-humble-minchah-flour-offering.jpg",
    "/art/vayikra-ashrei-humble-leader-accountability.jpg",
    "/art/vayikra-children-learning-torat-kohanim.jpg",
    "/art/tzav-perpetual-fire-esh-tamid.jpg",
    "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
    "/art/purim-megillah-mishloach-manot-joy.jpg",
    "/art/shemini-aaron-moses-blessing-israel.jpg",
    "/art/shemini-kosher-table-holiness-daily-life.jpg",
    "/art/tazria-brit-milah-joyful-welcome.jpg",
    "/art/tazria-kohen-compassion-reflection.jpg",
    "/art/tazria-garments-of-soul-renewal-linen.jpg",
    "/art/metzora-guarding-speech-clean-words.jpg",
    "/art/metzora-hidden-treasures-land-israel.jpg",
    "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",
    "/art/kedoshim-peah-corner-harvest-chesed.jpg",
    "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg",
    "/art/kedoshim-planting-trees-generations-neta-revai.jpg",
    "/art/emor-sacred-festivals-omer-counting.jpg",
    "/art/behar-shemittah-yovel-shofar-liberty.jpg",
    "/art/behar-sixth-year-triple-harvest-trust.jpg",
    "/art/behar-avodai-hem-spiritual-liberty.jpg",
    "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg",
    "/art/bechukotai-threshing-meets-vintage-peace.jpg",
    "/art/bechukotai-land-sabbath-rest-teshuvah.jpg",
    "/art/bechukotai-remembering-covenant-exile-hope.jpg",
    "/art/bechukotai-hekdesh-dedicating-home-field-sanctuary.jpg",
    "/art/bechukotai-erchin-sacred-value-every-soul.jpg",
    "/art/bamidbar-twelve-tribal-banners-encampment.jpg",
    "/art/bamidbar-tribe-of-levi-guardians-mishkan.jpg",
    "/art/naso-birkat-kohanim-priestly-blessing.jpg",
    "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg",
    "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",
    "/art/korach-aarons-blossoming-almond-staff.jpg",
    "/art/chukat-song-of-the-well-miriam-spring.jpg",
    "/art/chukat-aaron-mount-hor-eleazar-peace.jpg",
    "/art/chukat-zot-hatorah-tent-of-wisdom-arnon.jpg",
    "/art/balak-mah-tovu-tents-of-jacob.jpg",
    "/art/balak-narrow-vineyard-path-humble-speech.jpg",
    "/art/balak-gardens-riverside-cedars-star-jacob.jpg",
    "/art/pinchas-daughters-zelophehad-justice.jpg",
    "/art/matot-sacred-word-keeping-promises.jpg",
    "/art/masei-forty-two-journeys-cities-of-refuge.jpg",
    "/art/masei-father-child-remembering-wilderness-stations.jpg",
    "/art/masei-levite-teaching-cities-open-gates-refuge.jpg",
    "/art/devarim-moses-farewell-teaching-jordan.jpg",
    "/art/devarim-carried-like-father-child-seir-provision.jpg",
    "/art/devarim-shabbat-chazon-vision-rebuilding-love.jpg",
    "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg",
    "/art/vaetchanan-nachamu-comfort-neighbor-peace.jpg",
    "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg",
    "/art/reeh-open-hand-tzedakah-festival-joy.jpg",
    "/art/shoftim-tzedek-tzedek-tirdof-city-gates.jpg",
    "/art/ki-teitzei-hashavat-aveidah-returning-lost-sheep.jpg",
    "/art/ki-tavo-bikkurim-joyful-procession-jerusalem.jpg",
    "/art/nitzavim-all-israel-standing-together-choose-life.jpg",
    "/art/nitzavim-lo-bashamayim-torah-close-heart.jpg",
    "/art/nitzavim-ingathering-ends-of-heaven-teshuvah.jpg",
    "/art/nitzavim-selichot-elul-dawn-open-heart.jpg",
    "/art/vayeilech-hakhel-writing-torah-scroll-generation.jpg",
    "/art/haazinu-song-of-heaven-earth-rain-dew.jpg",
    "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg",
    "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg",
    "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg",
    "/art/bereshit-garden-of-eden-four-rivers-stewardship.jpg",
    "/art/bereshit-noah-found-grace-shabbat-blessing.jpg",
    "/art/noach-seven-noahide-laws-stewardship-ararat.jpg",
    "/art/noach-shem-ever-seventy-nations-shinar.jpg",
    "/art/lech-lecha-journey-from-haran-souls-canaan.jpg",
    "/art/lech-lecha-covenant-new-names-beer-lachai-roi.jpg",
    "/art/vayera-abraham-plea-mercy-justice-hebron.jpg",
    "/art/vayera-beer-sheva-covenant-peace-eshel-inn.jpg",
    "/art/chayei-sara-rebecca-kindness-well-camels.jpg",
    "/art/chayei-sara-eliezer-faithful-mission-hospitality-haran.jpg",
    "/art/toldot-isaac-wells-of-peace-rechovot.jpg",
    "/art/chanukah-window-menorah.jpg",
    "/art/shabbat-lights-peace.jpg",
]

# Timeless Holy Land landscapes, Torah scrolls & Shabbat/sanctuary plates safe for ANY Parashah
UNIVERSAL_SANCTUARY_ARTS = [
    "/art/hebron-oaks-mamre.jpg",
    "/art/canaan-olive-groves.jpg",
    "/art/jordan-valley-dawn.jpg",
    "/art/shechem-valley-gates.jpg",
    "/art/samson-wheat-fields.jpg",
    "/art/negev-desert-pillars.jpg",
    "/art/galilee-kinneret-stars.jpg",
    "/art/jerusalem-western-wall-dawn.jpg",
    "/art/jerusalem-scroll.jpg",
    "/art/torah-scribe-sofer.jpg",
    "/art/sacred-symbols.jpg",
    "/art/promised-land.jpg",
    "/art/shabbat-lights-peace.jpg",
    "/art/shabbat-table-candles.jpg",
    "/art/havdalah-braided-candle.jpg",
    "/art/psalms-harp-jerusalem.jpg",
    "/art/nehemiah-walls-dawn.jpg",
    "/art/solomon-temple.jpg",
    "/art/abraham-stars.jpg",
    "/art/rachel-well-haran.jpg",
    "/art/creation-shabbat.jpg",
]

# Story-locked paintings that must ONLY appear in their matching Parashah / explicit narrative
STORY_LOCKED_PARASHA_ARTS = {
    "/art/jacob-esau-reunion.jpg": {"vayishlach"},
    "/art/jacob-angel-dawn.jpg": {"vayishlach"},
    "/art/esau-riders-horizon.jpg": {"vayishlach"},
    "/art/jacob-gifts-caravan.jpg": {"vayishlach"},
    "/art/rachel-road-bethlehem.jpg": {"vayishlach"},
    "/art/burning-bush.jpg": {"shemot", "vaera"},
    "/art/exodus-sea.jpg": {"beshalach", "bo", "achrei-mot", "acharei-mot"},
    "/art/egypt-bondage-pithom-ramses.jpg": {"shemot", "vaera"},
    "/art/moses-basket-nile-reeds.jpg": {"shemot"},
    "/art/moses-staff-serpent-horeb.jpg": {"shemot", "vaera"},
    "/art/shemot-moses-aaron-reunion-horeb.jpg": {"shemot"},
    "/art/moses-aaron-before-pharaoh.jpg": {"shemot", "vaera", "bo"},
    "/art/vaera-four-expressions-redemption.jpg": {"vaera", "bo"},
    "/art/vaera-nile-waters-blood.jpg": {"vaera"},
    "/art/vaera-goshen-light-distinction.jpg": {"vaera", "bo"},
    "/art/vaera-hail-fire-ice-egypt.jpg": {"vaera"},
    "/art/bo-darkness-light-goshen.jpg": {"bo"},
    "/art/bo-kiddush-hachodesh-new-moon.jpg": {"bo"},
    "/art/bo-exodus-egypt-dawn.jpg": {"bo", "beshalach", "achrei-mot", "acharei-mot"},
    "/art/bo-vehigadeta-levincha-tefillin-heritage.jpg": {"bo"},
    "/art/beshalach-song-of-the-sea.jpg": {"beshalach"},
    "/art/beshalach-elim-twelve-springs-seventy-palms.jpg": {"beshalach", "masei", "matot-masei"},
    "/art/beshalach-manna-wilderness-dawn.jpg": {"beshalach", "eikev", "ekev"},
    "/art/beshalach-water-from-rock-horeb.jpg": {"beshalach", "chukat", "chukas"},
    "/art/yitro-jethro-moses-reunion-meal.jpg": {"yitro"},
    "/art/yitro-counsel-judges-tents.jpg": {"yitro", "pinchas", "devarim", "shoftim", "vayeilech", "nitzavim-vayeilech"},
    "/art/yitro-kingdom-of-priests-eagles-wings.jpg": {"yitro", "shavuot"},
    "/art/yitro-encampment-mount-sinai.jpg": {"yitro", "bamidbar", "shavuot"},
    "/art/yitro-matan-torah-sinai-shofar.jpg": {"yitro", "beha'alotcha", "beha-alotcha", "behaalotecha", "vaetchanan", "shavuot"},
    "/art/mishpatim-shulchan-aruch-dignity-table.jpg": {"mishpatim"},
    "/art/mishpatim-city-gate-healing-safeguard.jpg": {"mishpatim"},
    "/art/mishpatim-faithful-guardian-stewardship.jpg": {"mishpatim"},
    "/art/mishpatim-compassion-cloak-sunset.jpg": {"mishpatim", "kedoshim", "behar", "ki-tetzei", "ki-teitzei"},
    "/art/mishpatim-helping-burdened-donkey.jpg": {"mishpatim", "ki-tetzei", "ki-teitzei"},
    "/art/mishpatim-shemittah-shalosh-regalim-bikkurim.jpg": {"mishpatim", "behar", "behar-bechukotai", "re'eh", "re-eh", "reeh"},
    "/art/mishpatim-naaseh-venishma-covenant-sinai.jpg": {"mishpatim", "shavuot"},
    "/art/terumah-willing-heart-gifts.jpg": {"terumah", "vayakhel", "pekudei", "nasso", "naso"},
    "/art/terumah-golden-ark-shulchan.jpg": {"terumah", "tetzaveh", "vayakhel", "pekudei", "nasso", "naso"},
    "/art/terumah-seven-branch-menorah.jpg": {"terumah", "tetzaveh", "vayakhel", "pekudei", "beha'alotcha", "beha-alotcha", "behaalotecha"},
    "/art/terumah-courtyard-altar-linen-hangings.jpg": {"terumah", "vayakhel", "pekudei", "vayakhel-pekudei"},
    "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg": {"tetzaveh", "emor", "beha'alotcha", "beha-alotcha", "behaalotecha"},
    "/art/tetzaveh-choshen-breastplate-vestments.jpg": {"tetzaveh", "pekudei", "tzav"},
    "/art/tetzaveh-golden-incense-altar-ketoret.jpg": {"tetzaveh", "ki-tisa", "vayakhel", "pekudei", "shmini", "shemini", "achrei-mot", "acharei-mot", "korach"},
    "/art/ki-tisa-half-shekel-equal-unity.jpg": {"ki-tisa", "vayakhel", "pekudei", "bamidbar"},
    "/art/ki-tisa-copper-laver-mirrors.jpg": {"ki-tisa", "vayakhel", "pekudei", "metzora", "chukat", "chukas"},
    "/art/ki-tisa-ohel-moed-seekers-joshua.jpg": {"ki-tisa"},
    "/art/ki-tisa-second-tablets-thirteen-attributes.jpg": {"ki-tisa", "eikev", "ekev", "yom-kippur"},
    "/art/vayakhel-wise-hearted-artisans-weaving.jpg": {"vayakhel", "pekudei"},
    "/art/pekudei-mishkan-accounting-moses-blessing.jpg": {"pekudei", "vayakhel", "bamidbar", "korach"},
    "/art/pekudei-cloud-of-glory-mishkan-completion.jpg": {"pekudei", "nasso", "naso", "beha'alotcha", "beha-alotcha", "behaalotecha"},
    "/art/vayikra-humble-call-ohel-moed.jpg": {"vayikra", "tzav", "shmini", "shemini"},
    "/art/vayikra-humble-minchah-flour-offering.jpg": {"vayikra", "tzav", "metzora", "korach"},
    "/art/vayikra-ashrei-humble-leader-accountability.jpg": {"vayikra"},
    "/art/vayikra-children-learning-torat-kohanim.jpg": {"vayikra", "tazria", "vaetchanan", "shavuot"},
    "/art/tzav-perpetual-fire-esh-tamid.jpg": {"tzav", "shmini", "shemini"},
    "/art/tzav-todah-thanksgiving-forty-loaves.jpg": {"tzav", "emor", "beha'alotcha", "beha-alotcha", "behaalotecha", "sh'lach", "sh-lach", "shelach", "shlach"},
    "/art/purim-megillah-mishloach-manot-joy.jpg": {"tetzaveh", "ki-tisa", "vayikra", "tzav", "purim"},
    "/art/shemini-aaron-moses-blessing-israel.jpg": {"shmini", "shemini", "tazria", "emor", "nasso", "naso", "korach"},
    "/art/shemini-kosher-table-holiness-daily-life.jpg": {"shmini", "shemini", "metzora", "kedoshim", "matot", "matot-masei", "reeh", "re'eh", "re-eh"},
    "/art/tazria-brit-milah-joyful-welcome.jpg": {"tazria", "lech-lecha"},
    "/art/tazria-kohen-compassion-reflection.jpg": {"tazria", "tazria-metzora", "metzora"},
    "/art/tazria-garments-of-soul-renewal-linen.jpg": {"tazria", "tazria-metzora", "metzora"},
    "/art/metzora-guarding-speech-clean-words.jpg": {"tazria", "metzora", "matot", "matot-masei"},
    "/art/metzora-hidden-treasures-land-israel.jpg": {"metzora", "tazria-metzora"},
    "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg": {"achrei-mot", "acharei-mot", "yom-kippur", "v'zot-haberachah", "v-zot-haberachah", "vezot-haberachah"},
    "/art/kedoshim-peah-corner-harvest-chesed.jpg": {"kedoshim", "emor", "behar", "ki-tetzei", "ki-teitzei"},
    "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg": {"kedoshim", "behar", "matot", "matot-masei", "shoftim", "ki-tetzei", "ki-teitzei"},
    "/art/kedoshim-planting-trees-generations-neta-revai.jpg": {"kedoshim", "achrei-mot-kedoshim", "acharei-mot-kedoshim", "tu-bishvat"},
    "/art/emor-sacred-festivals-omer-counting.jpg": {"emor", "pinchas", "reeh", "re'eh", "re-eh"},
    "/art/behar-shemittah-yovel-shofar-liberty.jpg": {"behar", "bechukotai", "reeh", "re'eh", "re-eh"},
    "/art/behar-sixth-year-triple-harvest-trust.jpg": {"behar", "behar-bechukotai", "bechukotai"},
    "/art/behar-avodai-hem-spiritual-liberty.jpg": {"behar", "behar-bechukotai"},
    "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg": {"bechukotai", "behar", "ekev", "eikev"},
    "/art/bechukotai-threshing-meets-vintage-peace.jpg": {"bechukotai", "behar-bechukotai"},
    "/art/bechukotai-land-sabbath-rest-teshuvah.jpg": {"bechukotai", "behar-bechukotai"},
    "/art/bechukotai-remembering-covenant-exile-hope.jpg": {"bechukotai", "behar-bechukotai"},
    "/art/bechukotai-hekdesh-dedicating-home-field-sanctuary.jpg": {"bechukotai", "behar-bechukotai"},
    "/art/bechukotai-erchin-sacred-value-every-soul.jpg": {"bechukotai", "behar-bechukotai"},
    "/art/bamidbar-twelve-tribal-banners-encampment.jpg": {"bamidbar", "nasso", "naso", "beha'alotcha", "beha-alotcha", "behaalotecha", "balak", "pinchas"},
    "/art/bamidbar-tribe-of-levi-guardians-mishkan.jpg": {"bamidbar", "nasso", "naso", "korach"},
    "/art/naso-birkat-kohanim-priestly-blessing.jpg": {"nasso", "naso", "bamidbar"},
    "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg": {"beha'alotcha", "beha-alotcha", "behaalotecha", "pinchas"},
    "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg": {"sh'lach", "sh-lach", "shelach", "shlach", "devarim"},
    "/art/korach-aarons-blossoming-almond-staff.jpg": {"korach"},
    "/art/chukat-song-of-the-well-miriam-spring.jpg": {"chukat", "chukas"},
    "/art/chukat-aaron-mount-hor-eleazar-peace.jpg": {"chukat", "chukas"},
    "/art/chukat-zot-hatorah-tent-of-wisdom-arnon.jpg": {"chukat", "chukas"},
    "/art/balak-mah-tovu-tents-of-jacob.jpg": {"balak"},
    "/art/balak-narrow-vineyard-path-humble-speech.jpg": {"balak"},
    "/art/balak-gardens-riverside-cedars-star-jacob.jpg": {"balak"},
    "/art/pinchas-daughters-zelophehad-justice.jpg": {"pinchas", "masei", "matot-masei"},
    "/art/matot-sacred-word-keeping-promises.jpg": {"matot", "matot-masei"},
    "/art/masei-forty-two-journeys-cities-of-refuge.jpg": {"masei", "matot-masei", "shoftim"},
    "/art/masei-father-child-remembering-wilderness-stations.jpg": {"masei", "matot-masei", "devarim"},
    "/art/masei-levite-teaching-cities-open-gates-refuge.jpg": {"masei", "matot-masei", "shoftim"},
    "/art/devarim-moses-farewell-teaching-jordan.jpg": {"devarim", "vaetchanan", "nitzavim", "vayeilech", "nitzavim-vayeilech", "ha'azinu", "ha-azinu", "haazinu", "v'zot-haberachah", "v-zot-haberachah", "vezot-haberachah"},
    "/art/devarim-carried-like-father-child-seir-provision.jpg": {"devarim"},
    "/art/devarim-shabbat-chazon-vision-rebuilding-love.jpg": {"devarim", "vaetchanan"},
    "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg": {"vaetchanan", "eikev", "ekev"},
    "/art/vaetchanan-nachamu-comfort-neighbor-peace.jpg": {"vaetchanan", "devarim"},
    "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg": {"eikev", "ekev", "ki-tavo"},
    "/art/reeh-open-hand-tzedakah-festival-joy.jpg": {"re'eh", "re-eh", "reeh", "ki-teitzei", "ki-tetzei", "ki-tavo"},
    "/art/shoftim-tzedek-tzedek-tirdof-city-gates.jpg": {"shoftim"},
    "/art/ki-teitzei-hashavat-aveidah-returning-lost-sheep.jpg": {"ki-teitzei", "ki-tetzei"},
    "/art/ki-tavo-bikkurim-joyful-procession-jerusalem.jpg": {"ki-tavo", "shavuot"},
    "/art/nitzavim-all-israel-standing-together-choose-life.jpg": {"nitzavim", "nitzavim-vayeilech"},
    "/art/nitzavim-lo-bashamayim-torah-close-heart.jpg": {"nitzavim", "nitzavim-vayeilech"},
    "/art/nitzavim-ingathering-ends-of-heaven-teshuvah.jpg": {"nitzavim", "nitzavim-vayeilech"},
    "/art/nitzavim-selichot-elul-dawn-open-heart.jpg": {"nitzavim", "vayeilech", "nitzavim-vayeilech"},
    "/art/vayeilech-hakhel-writing-torah-scroll-generation.jpg": {"vayeilech", "nitzavim-vayeilech"},
    "/art/haazinu-song-of-heaven-earth-rain-dew.jpg": {"ha'azinu", "ha-azinu", "haazinu"},
    "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg": {"ha'azinu", "ha-azinu", "haazinu", "vayeilech"},
    "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg": {"v'zot-haberachah", "v-zot-haberachah", "vezot-haberachah", "simchat-torah"},
    "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg": {"v'zot-haberachah", "v-zot-haberachah", "vezot-haberachah", "simchat-torah"},
    "/art/bereshit-garden-of-eden-four-rivers-stewardship.jpg": {"bereshit", "bereishit"},
    "/art/bereshit-noah-found-grace-shabbat-blessing.jpg": {"bereshit", "bereishit", "noach"},
    "/art/noach-seven-noahide-laws-stewardship-ararat.jpg": {"noach", "noah"},
    "/art/noach-shem-ever-seventy-nations-shinar.jpg": {"noach", "noah"},
    "/art/lech-lecha-journey-from-haran-souls-canaan.jpg": {"lech-lecha"},
    "/art/lech-lecha-covenant-new-names-beer-lachai-roi.jpg": {"lech-lecha"},
    "/art/vayera-abraham-plea-mercy-justice-hebron.jpg": {"vayera"},
    "/art/vayera-beer-sheva-covenant-peace-eshel-inn.jpg": {"vayera"},
    "/art/chayei-sara-rebecca-kindness-well-camels.jpg": {"chayei-sara", "chayei-sarah"},
    "/art/chayei-sara-eliezer-faithful-mission-hospitality-haran.jpg": {"chayei-sara", "chayei-sarah"},
    "/art/toldot-isaac-wells-of-peace-rechovot.jpg": {"toldot"},
    "/art/joseph-egypt.jpg": {"vayeshev", "miketz", "vayigash", "vayechi"},
    "/art/chanukah-menorah.jpg": {"vayeshev", "miketz"},
    "/art/passover-seder-table.jpg": {"bo", "tzav", "achrei-mot", "acharei-mot"},
    "/art/sinai-tablets.jpg": {"yitro", "mishpatim", "ki-tisa", "vaetchanan"},
    "/art/mishkan-tabernacle.jpg": {"terumah", "tetzaveh", "vayakhel", "pekudei", "vayikra", "tzav", "shmini", "shemini", "korach"},
    "/art/noah-rainbow.jpg": {"noach"},
    "/art/akedah-moriah.jpg": {"vayera"},
    "/art/jonah-sea.jpg": {"yom-kippur", "haazinu", "ha'azinu", "ha-azinu", "v'zot-haberachah", "v-zot-haberachah", "vezot-haberachah"},
    "/art/esther-shushan.jpg": {"tetzaveh", "ki-tisa", "vayikra", "tzav", "purim"},
    "/art/daniel-babylon-window.jpg": {"daniel"},
    "/art/elijah-horeb.jpg": {"pinchas"},
    "/art/ruth-harvest.jpg": {"bamidbar", "shavuot"},
    "/art/sukkot-arba-minim.jpg": {"emor", "haazinu", "ha'azinu", "ha-azinu", "v'zot-haberachah", "v-zot-haberachah", "vezot-haberachah"},
    "/art/joseph-granaries-famine.jpg": {"miketz", "vayigash"},
    "/art/joseph-brothers-grain-sacks.jpg": {"miketz", "vayigash"},
    "/art/benjamin-silver-goblet-sack.jpg": {"miketz", "vayigash"},
    "/art/vayeshev-sheaves-stars.jpg": {"vayeshev", "miketz", "vayigash"},
    "/art/joseph-coat-shechem.jpg": {"vayeshev", "miketz"},
    "/art/joseph-pit-caravan.jpg": {"vayeshev", "miketz"},
    "/art/joseph-silver-coins-midianites.jpg": {"vayeshev", "miketz"},
    "/art/jacob-torn-coat-hebron.jpg": {"vayeshev", "miketz", "vayigash"},
    "/art/judah-tamar-signet-staff.jpg": {"vayeshev", "miketz", "vayigash"},
    "/art/potiphar-house-integrity.jpg": {"vayeshev", "miketz"},
    "/art/joseph-prison-dreams.jpg": {"vayeshev", "miketz"},
    "/art/pharaoh-nile-grain-dreams.jpg": {"miketz"},
    "/art/judah-pleads-before-joseph.jpg": {"vayigash"},
    "/art/joseph-reveals-ani-yosef.jpg": {"vayigash"},
    "/art/pharaoh-wagons-jacob-hebron.jpg": {"vayigash"},
    "/art/vayigash-seventy-souls-beersheba-egypt.jpg": {"vayigash"},
    "/art/jacob-joseph-reunion-goshen.jpg": {"vayigash", "vayechi"},
    "/art/vayigash-jacob-blessing-pharaoh-nile.jpg": {"vayigash"},
    "/art/jacob-blessing-ephraim-menashe.jpg": {"vayechi"},
    "/art/jacob-blessing-twelve-tribes.jpg": {"vayechi"},
    "/art/vayechi-issachar-zebulun-ben-porat-yosef.jpg": {"vayechi"},
    "/art/vayechi-joseph-comforts-brothers-forgiveness.jpg": {"vayechi"},
    "/art/hebron-machpelah-procession.jpg": {"vayechi", "chayei-sara", "chayei-sarah"},
    "/art/vayechi-joseph-pakod-yifkod-chazak.jpg": {"vayechi"},
    "/art/chanukah-window-menorah.jpg": {"vayeshev", "miketz"},
    "/art/shavuot-bikkurim-basket.jpg": {"emor", "bamidbar", "nasso", "naso", "beha'alotcha", "beha-alotcha", "behaalotecha", "ki-tavo", "shavuot"},
    "/art/rosh-hashanah-shofar.jpg": {"nitzavim", "vayeilech", "nitzavim-vayeilech", "haazinu", "ha'azinu", "ha-azinu", "rosh-hashanah"},
    "/art/yom-kippur-white-ark.jpg": {"achrei-mot", "acharei-mot", "haazinu", "ha'azinu", "ha-azinu", "v'zot-haberachah", "v-zot-haberachah", "vezot-haberachah", "yom-kippur"},
}

PARASHA_CURATED_EXTRAS = {
    "vayeshev": [
        "/art/vayeshev-sheaves-stars.jpg",
        "/art/joseph-coat-shechem.jpg",
        "/art/joseph-pit-caravan.jpg",
        "/art/joseph-silver-coins-midianites.jpg",
        "/art/jacob-torn-coat-hebron.jpg",
        "/art/judah-tamar-signet-staff.jpg",
        "/art/potiphar-house-integrity.jpg",
        "/art/joseph-prison-dreams.jpg",
        "/art/joseph-egypt.jpg",
        "/art/chanukah-window-menorah.jpg",
        "/art/chanukah-menorah.jpg",
        "/art/jacobs-ladder.jpg",
        "/art/jacob-camp-night.jpg",
        "/art/bethel-altar-stones.jpg",
    ],
    "miketz": [
        "/art/pharaoh-nile-grain-dreams.jpg",
        "/art/joseph-egypt.jpg",
        "/art/joseph-granaries-famine.jpg",
        "/art/joseph-brothers-grain-sacks.jpg",
        "/art/benjamin-silver-goblet-sack.jpg",
        "/art/chanukah-window-menorah.jpg",
        "/art/chanukah-menorah.jpg",
        "/art/vayeshev-sheaves-stars.jpg",
        "/art/joseph-prison-dreams.jpg",
        "/art/joseph-silver-coins-midianites.jpg",
        "/art/jacob-torn-coat-hebron.jpg",
        "/art/potiphar-house-integrity.jpg",
        "/art/joseph-coat-shechem.jpg",
    ],
    "vayigash": [
        "/art/judah-pleads-before-joseph.jpg",
        "/art/joseph-reveals-ani-yosef.jpg",
        "/art/pharaoh-wagons-jacob-hebron.jpg",
        "/art/vayigash-seventy-souls-beersheba-egypt.jpg",
        "/art/jacob-joseph-reunion-goshen.jpg",
        "/art/vayigash-jacob-blessing-pharaoh-nile.jpg",
        "/art/benjamin-silver-goblet-sack.jpg",
        "/art/joseph-brothers-grain-sacks.jpg",
        "/art/joseph-granaries-famine.jpg",
        "/art/joseph-egypt.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/jacob-torn-coat-hebron.jpg",
        "/art/judah-tamar-signet-staff.jpg",
        "/art/vayeshev-sheaves-stars.jpg",
    ],
    "vayechi": [
        "/art/jacob-blessing-ephraim-menashe.jpg",
        "/art/jacob-blessing-twelve-tribes.jpg",
        "/art/vayechi-issachar-zebulun-ben-porat-yosef.jpg",
        "/art/vayechi-joseph-comforts-brothers-forgiveness.jpg",
        "/art/hebron-machpelah-procession.jpg",
        "/art/vayechi-joseph-pakod-yifkod-chazak.jpg",
        "/art/jacob-joseph-reunion-goshen.jpg",
        "/art/joseph-egypt.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/promised-land.jpg",
        "/art/shabbat-lights-peace.jpg",
    ],
    "shemot": [
        "/art/egypt-bondage-pithom-ramses.jpg",
        "/art/moses-basket-nile-reeds.jpg",
        "/art/burning-bush.jpg",
        "/art/moses-staff-serpent-horeb.jpg",
        "/art/shemot-moses-aaron-reunion-horeb.jpg",
        "/art/moses-aaron-before-pharaoh.jpg",
        "/art/negev-desert-pillars.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/shabbat-table-candles.jpg",
    ],
    "vaera": [
        "/art/vaera-four-expressions-redemption.jpg",
        "/art/vaera-nile-waters-blood.jpg",
        "/art/vaera-goshen-light-distinction.jpg",
        "/art/vaera-hail-fire-ice-egypt.jpg",
        "/art/moses-aaron-before-pharaoh.jpg",
        "/art/moses-staff-serpent-horeb.jpg",
        "/art/egypt-bondage-pithom-ramses.jpg",
        "/art/burning-bush.jpg",
        "/art/negev-desert-pillars.jpg",
        "/art/shabbat-table-candles.jpg",
    ],
    "bo": [
        "/art/bo-darkness-light-goshen.jpg",
        "/art/bo-kiddush-hachodesh-new-moon.jpg",
        "/art/bo-exodus-egypt-dawn.jpg",
        "/art/bo-vehigadeta-levincha-tefillin-heritage.jpg",
        "/art/passover-seder-table.jpg",
        "/art/moses-aaron-before-pharaoh.jpg",
        "/art/vaera-goshen-light-distinction.jpg",
        "/art/negev-desert-pillars.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/shabbat-table-candles.jpg",
    ],
    "beshalach": [
        "/art/bo-exodus-egypt-dawn.jpg",
        "/art/exodus-sea.jpg",
        "/art/beshalach-song-of-the-sea.jpg",
        "/art/beshalach-elim-twelve-springs-seventy-palms.jpg",
        "/art/beshalach-manna-wilderness-dawn.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/beshalach-water-from-rock-horeb.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "yitro": [
        "/art/yitro-jethro-moses-reunion-meal.jpg",
        "/art/yitro-counsel-judges-tents.jpg",
        "/art/yitro-kingdom-of-priests-eagles-wings.jpg",
        "/art/yitro-encampment-mount-sinai.jpg",
        "/art/yitro-matan-torah-sinai-shofar.jpg",
        "/art/sinai-tablets.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "mishpatim": [
        "/art/mishpatim-shulchan-aruch-dignity-table.jpg",
        "/art/mishpatim-city-gate-healing-safeguard.jpg",
        "/art/mishpatim-faithful-guardian-stewardship.jpg",
        "/art/mishpatim-compassion-cloak-sunset.jpg",
        "/art/mishpatim-helping-burdened-donkey.jpg",
        "/art/mishpatim-shemittah-shalosh-regalim-bikkurim.jpg",
        "/art/mishpatim-naaseh-venishma-covenant-sinai.jpg",
        "/art/sinai-tablets.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/shabbat-table-candles.jpg",
    ],
    "terumah": [
        "/art/terumah-willing-heart-gifts.jpg",
        "/art/terumah-golden-ark-shulchan.jpg",
        "/art/terumah-seven-branch-menorah.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/solomon-temple.jpg",
        "/art/terumah-courtyard-altar-linen-hangings.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/torah-scribe-sofer.jpg",
    ],
    "tetzaveh": [
        "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg",
        "/art/terumah-seven-branch-menorah.jpg",
        "/art/tetzaveh-choshen-breastplate-vestments.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/terumah-golden-ark-shulchan.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/solomon-temple.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "ki-tisa": [
        "/art/ki-tisa-half-shekel-equal-unity.jpg",
        "/art/ki-tisa-copper-laver-mirrors.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/ki-tisa-ohel-moed-seekers-joshua.jpg",
        "/art/sinai-tablets.jpg",
        "/art/ki-tisa-second-tablets-thirteen-attributes.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/torah-scribe-sofer.jpg",
    ],
    "vayakhel": [
        "/art/shabbat-table-candles.jpg",
        "/art/terumah-willing-heart-gifts.jpg",
        "/art/vayakhel-wise-hearted-artisans-weaving.jpg",
        "/art/terumah-golden-ark-shulchan.jpg",
        "/art/terumah-seven-branch-menorah.jpg",
        "/art/ki-tisa-copper-laver-mirrors.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/solomon-temple.jpg",
    ],
    "pekudei": [
        "/art/pekudei-mishkan-accounting-moses-blessing.jpg",
        "/art/tetzaveh-choshen-breastplate-vestments.jpg",
        "/art/terumah-willing-heart-gifts.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/terumah-golden-ark-shulchan.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",
        "/art/terumah-seven-branch-menorah.jpg",
        "/art/ki-tisa-copper-laver-mirrors.jpg",
    ],
    "vayikra": [
        "/art/vayikra-humble-call-ohel-moed.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/vayikra-humble-minchah-flour-offering.jpg",
        "/art/solomon-temple.jpg",
        "/art/vayikra-ashrei-humble-leader-accountability.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/vayikra-children-learning-torat-kohanim.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "tzav": [
        "/art/tzav-perpetual-fire-esh-tamid.jpg",
        "/art/esther-shushan.jpg",
        "/art/purim-megillah-mishloach-manot-joy.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/vayikra-humble-minchah-flour-offering.jpg",
        "/art/tetzaveh-choshen-breastplate-vestments.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/solomon-temple.jpg",
    ],
    "shmini": [
        "/art/shemini-aaron-moses-blessing-israel.jpg",
        "/art/tzav-perpetual-fire-esh-tamid.jpg",
        "/art/vayikra-humble-call-ohel-moed.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "shemini": [
        "/art/shemini-aaron-moses-blessing-israel.jpg",
        "/art/tzav-perpetual-fire-esh-tamid.jpg",
        "/art/vayikra-humble-call-ohel-moed.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "tazria": [
        "/art/tazria-brit-milah-joyful-welcome.jpg",
        "/art/vayikra-children-learning-torat-kohanim.jpg",
        "/art/shemini-aaron-moses-blessing-israel.jpg",
        "/art/metzora-guarding-speech-clean-words.jpg",
        "/art/tazria-kohen-compassion-reflection.jpg",
        "/art/tazria-garments-of-soul-renewal-linen.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/shabbat-lights-peace.jpg",
    ],
    "metzora": [
        "/art/metzora-guarding-speech-clean-words.jpg",
        "/art/ki-tisa-copper-laver-mirrors.jpg",
        "/art/vayikra-humble-minchah-flour-offering.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/metzora-hidden-treasures-land-israel.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "achrei-mot": [
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/bo-exodus-egypt-dawn.jpg",
        "/art/passover-seder-table.jpg",
        "/art/exodus-sea.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "acharei-mot": [
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/bo-exodus-egypt-dawn.jpg",
        "/art/passover-seder-table.jpg",
        "/art/exodus-sea.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "kedoshim": [
        "/art/kedoshim-peah-corner-harvest-chesed.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg",
        "/art/mishpatim-compassion-cloak-sunset.jpg",
        "/art/kedoshim-planting-trees-generations-neta-revai.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/torah-scribe-sofer.jpg",
    ],
    "emor": [
        "/art/shemini-aaron-moses-blessing-israel.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/emor-sacred-festivals-omer-counting.jpg",
        "/art/shavuot-bikkurim-basket.jpg",
        "/art/sukkot-arba-minim.jpg",
        "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "behar": [
        "/art/behar-shemittah-yovel-shofar-liberty.jpg",
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg",
        "/art/behar-sixth-year-triple-harvest-trust.jpg",
        "/art/kedoshim-peah-corner-harvest-chesed.jpg",
        "/art/mishpatim-compassion-cloak-sunset.jpg",
        "/art/behar-avodai-hem-spiritual-liberty.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/promised-land.jpg",
    ],
    "bechukotai": [
        "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg",
        "/art/bechukotai-threshing-meets-vintage-peace.jpg",
        "/art/bechukotai-land-sabbath-rest-teshuvah.jpg",
        "/art/bechukotai-remembering-covenant-exile-hope.jpg",
        "/art/bechukotai-hekdesh-dedicating-home-field-sanctuary.jpg",
        "/art/bechukotai-erchin-sacred-value-every-soul.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/promised-land.jpg",
    ],
    "bamidbar": [
        "/art/bamidbar-twelve-tribal-banners-encampment.jpg",
        "/art/ki-tisa-half-shekel-equal-unity.jpg",
        "/art/yitro-encampment-mount-sinai.jpg",
        "/art/pekudei-mishkan-accounting-moses-blessing.jpg",
        "/art/bamidbar-tribe-of-levi-guardians-mishkan.jpg",
        "/art/ruth-harvest.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/shavuot-bikkurim-basket.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "nasso": [
        "/art/naso-birkat-kohanim-priestly-blessing.jpg",
        "/art/terumah-golden-ark-shulchan.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/terumah-willing-heart-gifts.jpg",
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/bamidbar-twelve-tribal-banners-encampment.jpg",
        "/art/shavuot-bikkurim-basket.jpg",
    ],
    "naso": [
        "/art/naso-birkat-kohanim-priestly-blessing.jpg",
        "/art/terumah-golden-ark-shulchan.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/terumah-willing-heart-gifts.jpg",
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/bamidbar-twelve-tribal-banners-encampment.jpg",
        "/art/shavuot-bikkurim-basket.jpg",
    ],
    "beha'alotcha": [
        "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg",
        "/art/terumah-seven-branch-menorah.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",
        "/art/yitro-matan-torah-sinai-shofar.jpg",
        "/art/shavuot-bikkurim-basket.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg",
        "/art/negev-desert-pillars.jpg",
    ],
    "behaalotecha": [
        "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg",
        "/art/terumah-seven-branch-menorah.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",
        "/art/yitro-matan-torah-sinai-shofar.jpg",
        "/art/shavuot-bikkurim-basket.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg",
        "/art/negev-desert-pillars.jpg",
    ],
    "sh'lach": [
        "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/promised-land.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/samson-wheat-fields.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "shelach": [
        "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/promised-land.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/samson-wheat-fields.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "shlach": [
        "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/promised-land.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/samson-wheat-fields.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "korach": [
        "/art/korach-aarons-blossoming-almond-staff.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/shemini-aaron-moses-blessing-israel.jpg",
        "/art/pekudei-mishkan-accounting-moses-blessing.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/vayikra-humble-minchah-flour-offering.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/sacred-symbols.jpg",
    ],
    "chukat": [
        "/art/chukat-song-of-the-well-miriam-spring.jpg",
        "/art/ki-tisa-copper-laver-mirrors.jpg",
        "/art/beshalach-water-from-rock-horeb.jpg",
        "/art/chukat-aaron-mount-hor-eleazar-peace.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/chukat-zot-hatorah-tent-of-wisdom-arnon.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/promised-land.jpg",
        "/art/canaan-olive-groves.jpg",
    ],
    "chukas": [
        "/art/chukat-song-of-the-well-miriam-spring.jpg",
        "/art/ki-tisa-copper-laver-mirrors.jpg",
        "/art/beshalach-water-from-rock-horeb.jpg",
        "/art/chukat-aaron-mount-hor-eleazar-peace.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/chukat-zot-hatorah-tent-of-wisdom-arnon.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/promised-land.jpg",
        "/art/canaan-olive-groves.jpg",
    ],
    "balak": [
        "/art/balak-mah-tovu-tents-of-jacob.jpg",
        "/art/bamidbar-twelve-tribal-banners-encampment.jpg",
        "/art/balak-narrow-vineyard-path-humble-speech.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/balak-gardens-riverside-cedars-star-jacob.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/promised-land.jpg",
    ],
    "pinchas": [
        "/art/pinchas-daughters-zelophehad-justice.jpg",
        "/art/elijah-horeb.jpg",
        "/art/bamidbar-twelve-tribal-banners-encampment.jpg",
        "/art/yitro-counsel-judges-tents.jpg",
        "/art/emor-sacred-festivals-omer-counting.jpg",
        "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/promised-land.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "matot": [
        "/art/matot-sacred-word-keeping-promises.jpg",
        "/art/metzora-guarding-speech-clean-words.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg",
        "/art/promised-land.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "masei": [
        "/art/masei-forty-two-journeys-cities-of-refuge.jpg",
        "/art/masei-father-child-remembering-wilderness-stations.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/pinchas-daughters-zelophehad-justice.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/masei-levite-teaching-cities-open-gates-refuge.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/promised-land.jpg",
        "/art/hebron-oaks-mamre.jpg",
    ],
    "matot-masei": [
        "/art/matot-sacred-word-keeping-promises.jpg",
        "/art/masei-forty-two-journeys-cities-of-refuge.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/pinchas-daughters-zelophehad-justice.jpg",
        "/art/promised-land.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/negev-desert-pillars.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "devarim": [
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/yitro-counsel-judges-tents.jpg",
        "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",
        "/art/devarim-carried-like-father-child-seir-provision.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/devarim-shabbat-chazon-vision-rebuilding-love.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/promised-land.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "vaetchanan": [
        "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/yitro-matan-torah-sinai-shofar.jpg",
        "/art/sinai-tablets.jpg",
        "/art/vaetchanan-nachamu-comfort-neighbor-peace.jpg",
        "/art/vayikra-children-learning-torat-kohanim.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "eikev": [
        "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg",
        "/art/beshalach-manna-wilderness-dawn.jpg",
        "/art/ki-tisa-second-tablets-thirteen-attributes.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg",
        "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/samson-wheat-fields.jpg",
        "/art/promised-land.jpg",
    ],
    "ekev": [
        "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg",
        "/art/beshalach-manna-wilderness-dawn.jpg",
        "/art/ki-tisa-second-tablets-thirteen-attributes.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg",
        "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/samson-wheat-fields.jpg",
        "/art/promised-land.jpg",
    ],
    "re'eh": [
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",
        "/art/solomon-temple.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/behar-shemittah-yovel-shofar-liberty.jpg",
        "/art/emor-sacred-festivals-omer-counting.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "reeh": [
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",
        "/art/solomon-temple.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/behar-shemittah-yovel-shofar-liberty.jpg",
        "/art/emor-sacred-festivals-omer-counting.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "shoftim": [
        "/art/shoftim-tzedek-tzedek-tirdof-city-gates.jpg",
        "/art/yitro-counsel-judges-tents.jpg",
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg",
        "/art/torah-scribe-sofer.jpg",
        "/art/masei-forty-two-journeys-cities-of-refuge.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/shechem-valley-gates.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "ki-teitzei": [
        "/art/ki-teitzei-hashavat-aveidah-returning-lost-sheep.jpg",
        "/art/mishpatim-helping-burdened-donkey.jpg",
        "/art/mishpatim-compassion-cloak-sunset.jpg",
        "/art/kedoshim-peah-corner-harvest-chesed.jpg",
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg",
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/shabbat-lights-peace.jpg",
    ],
    "ki-tetzei": [
        "/art/ki-teitzei-hashavat-aveidah-returning-lost-sheep.jpg",
        "/art/mishpatim-helping-burdened-donkey.jpg",
        "/art/mishpatim-compassion-cloak-sunset.jpg",
        "/art/kedoshim-peah-corner-harvest-chesed.jpg",
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg",
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/shabbat-lights-peace.jpg",
    ],
    "ki-tavo": [
        "/art/ki-tavo-bikkurim-joyful-procession-jerusalem.jpg",
        "/art/shavuot-bikkurim-basket.jpg",
        "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg",
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",
        "/art/shechem-valley-gates.jpg",
        "/art/torah-scribe-sofer.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "nitzavim": [
        "/art/nitzavim-all-israel-standing-together-choose-life.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/nitzavim-lo-bashamayim-torah-close-heart.jpg",
        "/art/nitzavim-ingathering-ends-of-heaven-teshuvah.jpg",
        "/art/nitzavim-selichot-elul-dawn-open-heart.jpg",
        "/art/rosh-hashanah-shofar.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/promised-land.jpg",
    ],
    "vayeilech": [
        "/art/vayeilech-hakhel-writing-torah-scroll-generation.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/yitro-counsel-judges-tents.jpg",
        "/art/torah-scribe-sofer.jpg",
        "/art/jerusalem-western-wall-dawn.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/rosh-hashanah-shofar.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "nitzavim-vayeilech": [
        "/art/nitzavim-all-israel-standing-together-choose-life.jpg",
        "/art/vayeilech-hakhel-writing-torah-scroll-generation.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/torah-scribe-sofer.jpg",
        "/art/jerusalem-western-wall-dawn.jpg",
        "/art/rosh-hashanah-shofar.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/jerusalem-scroll.jpg",
    ],
    "ha'azinu": [
        "/art/haazinu-song-of-heaven-earth-rain-dew.jpg",
        "/art/rosh-hashanah-shofar.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg",
        "/art/jonah-sea.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/canaan-olive-groves.jpg",
    ],
    "ha-azinu": [
        "/art/haazinu-song-of-heaven-earth-rain-dew.jpg",
        "/art/rosh-hashanah-shofar.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg",
        "/art/jonah-sea.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/canaan-olive-groves.jpg",
    ],
    "haazinu": [
        "/art/haazinu-song-of-heaven-earth-rain-dew.jpg",
        "/art/rosh-hashanah-shofar.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg",
        "/art/jonah-sea.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/canaan-olive-groves.jpg",
    ],
    "v'zot-haberachah": [
        "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/sukkot-arba-minim.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/creation-shabbat.jpg",
    ],
    "v-zot-haberachah": [
        "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/sukkot-arba-minim.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/creation-shabbat.jpg",
    ],
    "vezot-haberachah": [
        "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/sukkot-arba-minim.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/creation-shabbat.jpg",
    ],
    "chayei-sara": [
        "/art/chayei-sara-rebecca-kindness-well-camels.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/hebron-machpelah-procession.jpg",
        "/art/chayei-sara-eliezer-faithful-mission-hospitality-haran.jpg",
        "/art/rachel-well-haran.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/promised-land.jpg",
    ],
    "chayei-sarah": [
        "/art/chayei-sara-rebecca-kindness-well-camels.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/hebron-machpelah-procession.jpg",
        "/art/chayei-sara-eliezer-faithful-mission-hospitality-haran.jpg",
        "/art/rachel-well-haran.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/promised-land.jpg",
    ],
    "toldot": [
        "/art/toldot-isaac-wells-of-peace-rechovot.jpg",
        "/art/samson-wheat-fields.jpg",
        "/art/negev-desert-pillars.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/abraham-stars.jpg",
        "/art/jerusalem-scroll.jpg",
        "/art/shabbat-table-candles.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/promised-land.jpg",
    ],
    "vayishlach": [
        "/art/esau-riders-horizon.jpg",
        "/art/jacob-gifts-caravan.jpg",
        "/art/jacob-angel-dawn.jpg",
        "/art/jacob-esau-reunion.jpg",
        "/art/jacob-camp-night.jpg",
        "/art/bethel-altar-stones.jpg",
        "/art/rachel-road-bethlehem.jpg",
        "/art/jacobs-ladder.jpg",
    ],
}


def get_parasha_safe_gallery(parasha_key: str = "") -> list:
    """Return a curated, story-authentic painting pool for this Parashah — NEVER leaking unrelated story paintings (like hugging brothers in Vayeshev!)."""
    p_slug = (parasha_key or "").lower().strip().replace(" ", "-")
    seen = set()
    out = []
    for art in PARASHA_CURATED_EXTRAS.get(p_slug, []):
        if art not in seen:
            seen.add(art)
            out.append(art)
    for art in PARASHA_STORY_ARTS.get(p_slug, ()):
        if art not in seen:
            seen.add(art)
            out.append(art)
    for art in UNIVERSAL_SANCTUARY_ARTS:
        if art not in seen:
            seen.add(art)
            out.append(art)
    for art in ALL_ILLUMINATED_ARTS:
        if art in seen:
            continue
        allowed_for = STORY_LOCKED_PARASHA_ARTS.get(art)
        if allowed_for and p_slug not in allowed_for:
            continue
        seen.add(art)
        out.append(art)
    return out

ART_CAPTIONS = {
    "/art/creation-shabbat.jpg": "Creation & the Crown of Sacred Rest · Bereshit",
    "/art/bereshit-garden-of-eden-four-rivers-stewardship.jpg": "The Garden of Eden — Living River, Fruitful Trees & Stewardship of Creation (Gen 2) · Bereshit",
    "/art/bereshit-noah-found-grace-shabbat-blessing.jpg": "'Noah Found Grace (Chen)' — Planting Cedars, Quiet Integrity & Hospitality (Gen 5–6) · Bereshit",
    "/art/noah-rainbow.jpg": "The Covenant of the Rainbow · Parashat Noach",
    "/art/noach-seven-noahide-laws-stewardship-ararat.jpg": "The Seven Noahide Laws & Stewardship of the Renewed Earth on Mount Ararat (Gen 9) · Noach",
    "/art/noach-shem-ever-seventy-nations-shinar.jpg": "The Study House of Shem & Ever, the Seventy Nations & the Unfinished Tower of Shinar (Gen 10–11) · Noach",
    "/art/abraham-stars.jpg": "Abraham Beneath the Countless Stars · Lech Lecha",
    "/art/lech-lecha-journey-from-haran-souls-canaan.jpg": "'Lech Lecha' — Abraham & Sarah Journeying From Haran With the Souls They Drew Close (Gen 12) · Lech-Lecha",
    "/art/lech-lecha-covenant-new-names-beer-lachai-roi.jpg": "Be'er Lachai Ro'i & The Covenant of New Names — Father of Many Nations (Gen 16–17) · Lech-Lecha",
    "/art/akedah-moriah.jpg": "Mount Moriah at Dawn — The Ram in the Thicket · Vayera",
    "/art/vayera-abraham-plea-mercy-justice-hebron.jpg": "Abraham's Plea for Justice & Mercy on the Hebron Overlook & Hospitality at the Gate (Gen 18–19) · Vayera",
    "/art/vayera-beer-sheva-covenant-peace-eshel-inn.jpg": "Be'er Sheva — The Covenant of Peace, Seven Ewe Lambs & Abraham's Welcoming Eshel Inn (Gen 21) · Vayera",
    "/art/rachel-well-haran.jpg": "The Well of Haran at Golden Hour · Vayetzei",
    "/art/jacobs-ladder.jpg": "Jacob's Ladder Between Heaven & Earth · Vayetzei",
    "/art/jacob-camp-night.jpg": "Alone at the Jabbok Ford Beneath the Stars · Vayishlach",
    "/art/esau-riders-horizon.jpg": "Mount Seir Horizon — Distant Riders Across the Valley · Vayishlach",
    "/art/jacob-gifts-caravan.jpg": "The Caravan of Peace Gifts Crossing Gilead · Vayishlach",
    "/art/jacob-angel-dawn.jpg": "Peniel — Wrestling Until Dawn at the Jabbok Ford · Vayishlach",
    "/art/jacob-esau-reunion.jpg": "Jacob & Esau's Reconciliation on the Hills of Gilead · Vayishlach",
    "/art/bethel-altar-stones.jpg": "The Anointed Pillar of Bethel Beneath the Ancient Oak · Vayishlach",
    "/art/rachel-road-bethlehem.jpg": "The Quiet Stone Road to Bethlehem at Twilight · Vayishlach",
    "/art/joseph-coat-shechem.jpg": "The Woven Tunic of Colors in the Valley of Shechem · Vayeshev",
    "/art/shechem-valley-gates.jpg": "The Gates of Ancient Shechem Between Gerizim & Ebal · Vayishlach",
    "/art/hebron-oaks-mamre.jpg": "The Ancient Oaks of Mamre in the Hills of Hebron · Vayera & Vayishlach",
    "/art/jordan-valley-dawn.jpg": "Sunrise Over the Jordan Valley & Hills of Gilead · Land of Promise",
    "/art/canaan-olive-groves.jpg": "Terraced Olive Groves & Pomegranates of Judea · Eretz Yisrael",
    "/art/samson-wheat-fields.jpg": "Golden Wheat Fields & Vineyards of Judea · Book of Judges",
    "/art/psalms-harp-jerusalem.jpg": "The Cedar Harp Overlooking Jerusalem at Twilight · Tehillim",
    "/art/daniel-babylon-window.jpg": "Window Facing Jerusalem Beneath the Babylonian Stars · Book of Daniel",
    "/art/nehemiah-walls-dawn.jpg": "Rebuilding the Golden Walls of Jerusalem at Dawn · Book of Nehemiah",
    "/art/shavuot-bikkurim-basket.jpg": "Basket of Bikkurim — The Seven Species of Israel · Shavuot",
    "/art/rosh-hashanah-shofar.jpg": "Shofar, Apples & Golden Honey on White Linen · Rosh Hashanah",
    "/art/yom-kippur-white-ark.jpg": "The White Parochet & Eternal Ner Tamid · Yom Kippur",
    "/art/havdalah-braided-candle.jpg": "Braided Havdalah Flame, Silver Cup & Spice Tower · Motzaei Shabbat",
    "/art/torah-scribe-sofer.jpg": "Kosher Parchment (Klaf) & Quill of the Sofer · Sacred Study",
    "/art/galilee-kinneret-stars.jpg": "Starlit Waters of the Kinneret & Hills of Safed · Night Watch",
    "/art/negev-desert-pillars.jpg": "Crimson Sandstone Canyons of the Paran Wilderness · Bamidbar",
    "/art/jerusalem-western-wall-dawn.jpg": "Pre-Dawn Rose-Gold Light Upon the Stones of Jerusalem · Kotel",
    "/art/vayeshev-sheaves-stars.jpg": "Joseph's Twin Dreams — Bowing Sheaves on Earth & Celestial Stars Above · Vayeshev",
    "/art/joseph-pit-caravan.jpg": "The Empty Cistern & Caravan of Fragrant Spices (Hashgachah Pratit) · Vayeshev",
    "/art/joseph-silver-coins-midianites.jpg": "Twenty Pieces of Silver & the Caravan Crossing Dothan · Vayeshev",
    "/art/jacob-torn-coat-hebron.jpg": "Jacob's Tent in Hebron — The Torn Tunic & Lamp of Enduring Hope · Vayeshev",
    "/art/judah-tamar-signet-staff.jpg": "Signet, Crimson Cord & Staff — Judah's Courageous Truth · Vayeshev",
    "/art/potiphar-house-integrity.jpg": "The Cloak Left Behind — Choosing Integrity in Private · Vayeshev",
    "/art/joseph-prison-dreams.jpg": "Sunlight in the Dungeon — The Cupbearer's Vine & Baker's Baskets · Vayeshev",
    "/art/pharaoh-nile-grain-dreams.jpg": "Golden Harvest by the Nile — Foresight in Years of Abundance · Miketz",
    "/art/joseph-granaries-famine.jpg": "Joseph's Royal Granaries — Sustaining the World in Famine · Miketz",
    "/art/joseph-brothers-grain-sacks.jpg": "The Brothers Bow in Egypt — Silver in the Grain Sacks · Miketz",
    "/art/benjamin-silver-goblet-sack.jpg": "The Silver Goblet in Benjamin's Sack — Solidarity Tested · Miketz",
    "/art/judah-pleads-before-joseph.jpg": "Vayigash — Judah Stepping Forward to Plead for Benjamin · Vayigash",
    "/art/joseph-reveals-ani-yosef.jpg": "Ani Yosef — Joseph Reveals Himself & Forgives His Brothers · Vayigash",
    "/art/pharaoh-wagons-jacob-hebron.jpg": "Pharaoh's Cedar Wagons (Agalot) — Jacob's Spirit Revives in Hebron · Vayigash",
    "/art/vayigash-seventy-souls-beersheba-egypt.jpg": "Seventy Souls Depart Beersheba Beneath Covenant Promise ('Al Tira') · Vayigash",
    "/art/jacob-joseph-reunion-goshen.jpg": "Jacob & Joseph Reunited in the Land of Goshen · Vayigash",
    "/art/vayigash-jacob-blessing-pharaoh-nile.jpg": "Patriarch Jacob Blessing Pharaoh & the Rising Nile · Vayigash",
    "/art/jacob-blessing-ephraim-menashe.jpg": "Jacob Crossing His Hands to Bless Ephraim & Menashe · Vayechi",
    "/art/jacob-blessing-twelve-tribes.jpg": "Patriarch Jacob Gathering All Twelve Tribes in Unity · Vayechi",
    "/art/vayechi-issachar-zebulun-ben-porat-yosef.jpg": "Zebulun & Issachar Partnership & 'Ben Porat Yosef' by the Spring · Vayechi",
    "/art/vayechi-joseph-comforts-brothers-forgiveness.jpg": "Joseph Comforting & Forgiving His Brothers ('G-d Meant It for Good') · Vayechi",
    "/art/hebron-machpelah-procession.jpg": "Ascending to Hebron & the Cave of Machpelah (Chazak!) · Vayechi",
    "/art/vayechi-joseph-pakod-yifkod-chazak.jpg": "Joseph's Fourth Generation, 'Pakod Yifkod' & Chazak Chazak VeNitchazek! · Vayechi",
    "/art/egypt-bondage-pithom-ramses.jpg": "Pithom, Ramses & the Courage of Shifrah & Puah · Shemot",
    "/art/moses-basket-nile-reeds.jpg": "Moses in the Basket of Reeds & Miriam's Watch · Shemot",
    "/art/moses-staff-serpent-horeb.jpg": "The Shepherd's Staff Transformed at Mount Horeb · Shemot",
    "/art/shemot-moses-aaron-reunion-horeb.jpg": "Aaron & Moses Meeting at Mount Horeb With Pure Unjealous Joy · Shemot",
    "/art/moses-aaron-before-pharaoh.jpg": "'Let My People Go!' — Moses & Aaron Before Pharaoh · Shemot",
    "/art/vaera-four-expressions-redemption.jpg": "Four Expressions of Redemption & Four Seder Cups · Vaera",
    "/art/vaera-nile-waters-blood.jpg": "Aaron Strikes the Nile & Hakarat HaTov (Gratitude) · Vaera",
    "/art/vaera-goshen-light-distinction.jpg": "The Miracle of Goshen Spared (Haflayah) · Vaera",
    "/art/vaera-hail-fire-ice-egypt.jpg": "Fire Inside Ice — The Seventh Plague of Hail · Vaera",
    "/art/bo-darkness-light-goshen.jpg": "The Ninth Plague of Darkness & Light in Every Dwelling · Bo",
    "/art/bo-kiddush-hachodesh-new-moon.jpg": "HaChodesh HaZeh Lachem — Sanctifying the New Moon · Bo",
    "/art/bo-exodus-egypt-dawn.jpg": "Yetziat Mitzrayim — The Exodus From Egypt at Golden Dawn · Bo",
    "/art/bo-vehigadeta-levincha-tefillin-heritage.jpg": "Vehigadeta LeVincha — 'Tell Your Child on That Day' (Tefillin & Heritage) · Bo",
    "/art/beshalach-song-of-the-sea.jpg": "Shirat HaYam — Song of the Sea & Miriam's Timbrels · Beshalach",
    "/art/beshalach-elim-twelve-springs-seventy-palms.jpg": "The Oasis of Elim (12 Springs & 70 Palms) & Sweetened Waters of Marah · Beshalach",
    "/art/beshalach-manna-wilderness-dawn.jpg": "Bread From Heaven — Gathering the Manna at Dawn · Beshalach",
    "/art/beshalach-water-from-rock-horeb.jpg": "Living Water From the Rock at Horeb (Be'er Miriam) · Beshalach",
    "/art/yitro-jethro-moses-reunion-meal.jpg": "Vayishma Yitro — Moses Honoring Jethro & Breaking Bread With the Elders · Yitro",
    "/art/yitro-counsel-judges-tents.jpg": "Jethro's Wise Counsel — Sharing Leadership & Courts of Truth · Yitro",
    "/art/yitro-kingdom-of-priests-eagles-wings.jpg": "A Kingdom of Priests & a Holy Nation — 'I Bore You on Eagles' Wings' · Yitro",
    "/art/yitro-encampment-mount-sinai.jpg": "K'Ish Echad B'Lev Echad — Israel Encamped in Unity at Sinai · Yitro",
    "/art/yitro-matan-torah-sinai-shofar.jpg": "Matan Torah — Thunder, Shofar & National Revelation at Sinai · Yitro",
    "/art/mishpatim-shulchan-aruch-dignity-table.jpg": "KeShulchan Aruch — Worker Dignity, Fair Scales & Honoring Parents · Mishpatim",
    "/art/mishpatim-city-gate-healing-safeguard.jpg": "Verapo Yerapei (Duty to Heal), City-Gate Peace & Covering the Open Pit · Mishpatim",
    "/art/mishpatim-faithful-guardian-stewardship.jpg": "Faithful Guardianship (Shomrim) & Protecting a Neighbor's Harvest · Mishpatim",
    "/art/mishpatim-compassion-cloak-sunset.jpg": "Returning a Neighbor's Cloak Before Sunset — Compassion in Law · Mishpatim",
    "/art/mishpatim-helping-burdened-donkey.jpg": "Azov Ta'azov Imo — Helping Unload a Rival's Burdened Donkey · Mishpatim",
    "/art/mishpatim-shemittah-shalosh-regalim-bikkurim.jpg": "Shemittah Open-Gate Sharing, Sabbath Rest & First Fruits · Mishpatim",
    "/art/mishpatim-naaseh-venishma-covenant-sinai.jpg": "Na'aseh VeNishma — Covenant at Mount Sinai & Twelve Standing Pillars · Mishpatim",
    "/art/terumah-willing-heart-gifts.jpg": "Gifts of a Willing Heart (Nediv Libo) — Building the Mishkan · Terumah",
    "/art/terumah-golden-ark-shulchan.jpg": "The Golden Ark (Aron HaBrit) & Table of Twelve Showbreads · Terumah",
    "/art/terumah-seven-branch-menorah.jpg": "The Seven-Branched Pure-Gold Menorah (Mikshah Achat) · Terumah",
    "/art/terumah-courtyard-altar-linen-hangings.jpg": "Mishkan Courtyard Altar, Stepless Ramp & Silver-Hooked Linen Hangings · Terumah",
    "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg": "Pure Pressed Olive Oil for the Perpetual Flame (Ner Tamid) · Tetzaveh",
    "/art/tetzaveh-choshen-breastplate-vestments.jpg": "The Choshen of Twelve Gemstones & Robe of Tekhelet (Bigdei Kehunah) · Tetzaveh",
    "/art/tetzaveh-golden-incense-altar-ketoret.jpg": "The Golden Incense Altar (Mizbeach HaKetoret) & Ascending Prayer · Tetzaveh",
    "/art/ki-tisa-half-shekel-equal-unity.jpg": "Machatzit HaShekel — The Silver Half-Shekel & Equal Dignity · Ki Tisa",
    "/art/ki-tisa-copper-laver-mirrors.jpg": "The Bronze Laver (Kiyor) Crafted From the Righteous Women's Mirrors · Ki Tisa",
    "/art/ki-tisa-ohel-moed-seekers-joshua.jpg": "The Tent of Meeting (Ohel Moed), Seekers & Young Joshua's Devotion · Ki Tisa",
    "/art/ki-tisa-second-tablets-thirteen-attributes.jpg": "The Second Tablets (Luchot Sheniyot) & Thirteen Attributes of Mercy · Ki Tisa",
    "/art/vayakhel-wise-hearted-artisans-weaving.jpg": "Wise-Hearted Artisans & Women Weaving the Mishkan ('Dayam!') · Vayakhel",
    "/art/pekudei-mishkan-accounting-moses-blessing.jpg": "Eleh Pekudei — Transparent Accounting & Moses Blessing the Builders · Pekudei",
    "/art/pekudei-cloud-of-glory-mishkan-completion.jpg": "The Cloud of Glory Fills the Completed Mishkan · Chazak Sefer Shemot",
    "/art/vayikra-humble-call-ohel-moed.jpg": "Vayikra — The Affectionate Call & Small Aleph of Humility · Vayikra",
    "/art/vayikra-humble-minchah-flour-offering.jpg": "The Poor Person's Flour Offering (Minchah) & Covenant of Salt · Vayikra",
    "/art/vayikra-ashrei-humble-leader-accountability.jpg": "Ashrei HaDor — Humble Leader Taking Personal Accountability · Vayikra",
    "/art/vayikra-children-learning-torat-kohanim.jpg": "'Let the Pure Study Purity' — Young Children & Sweet Honey · Vayikra",
    "/art/tzav-perpetual-fire-esh-tamid.jpg": "Esh Tamid — The Perpetual Altar Fire & Morning Service of Humility · Tzav",
    "/art/tzav-todah-thanksgiving-forty-loaves.jpg": "Korban Todah — The Thanksgiving Feast of Forty Loaves Shared in Joy · Tzav",
    "/art/purim-megillah-mishloach-manot-joy.jpg": "Purim Sameach — Megillat Esther, Mishloach Manot & Matanot LaEvyonim · Purim",
    "/art/shemini-aaron-moses-blessing-israel.jpg": "Yom HaShemini — Aaron & Moses Blessing Israel (Birkat Kohanim) · Shemini",
    "/art/shemini-kosher-table-holiness-daily-life.jpg": "Kashrut & Sanctifying Daily Life — Fins, Scales & Netilat Yadayim · Shemini",
    "/art/tazria-brit-milah-joyful-welcome.jpg": "Welcoming New Life — The Joyful Eighth-Day Covenant (Brit Milah) · Tazria",
    "/art/tazria-kohen-compassion-reflection.jpg": "The Kohen's Compassionate Gaze, Quiet Reflection & Judging Favorably · Tazria",
    "/art/tazria-garments-of-soul-renewal-linen.jpg": "Garments of the Soul — Thought, Speech & Action Renewed in Daylight · Tazria",
    "/art/metzora-guarding-speech-clean-words.jpg": "Shmirat HaLashon — Guarding Speech, Songbird Set Free & Hyssop · Metzora",
    "/art/metzora-hidden-treasures-land-israel.jpg": "Hidden Treasures in the Stones of Israel & Rebuilding a Bright Home · Metzora",
    "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg": "Yom Kippur Service — Pure White Linen (Bigdei Lavan) & Ketoret · Achrei Mot",
    "/art/kedoshim-peah-corner-harvest-chesed.jpg": "Pe'ah & Leket — Leaving the Corner of the Golden Harvest in Dignity · Kedoshim",
    "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg": "'Love Your Neighbor as Yourself' — Honoring Elders & Honest Scales · Kedoshim",
    "/art/kedoshim-planting-trees-generations-neta-revai.jpg": "Planting Fruit Trees for Future Generations (Orlah & Neta Revai) · Kedoshim",
    "/art/emor-sacred-festivals-omer-counting.jpg": "Mo'adei Hashem — Sacred Festivals, Omer Counting & Four Species · Emor",
    "/art/behar-shemittah-yovel-shofar-liberty.jpg": "Shemittah & Yovel — Sabbath of the Land & Jubilee Shofar of Liberty · Behar",
    "/art/behar-sixth-year-triple-harvest-trust.jpg": "The Sixth-Year Triple Harvest & Trusting Heaven's Blessing (Bitachon) · Behar",
    "/art/behar-avodai-hem-spiritual-liberty.jpg": "'For Unto Me Are Israel Servants' — True Spiritual Liberty & Reunion · Behar",
    "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg": "Im Bechukotai Telechu — Gentle Rain & Peace in the Land · Chazak Sefer Vayikra",
    "/art/bechukotai-threshing-meets-vintage-peace.jpg": "'Your Threshing Shall Reach the Vintage' & Peace in the Land · Bechukotai",
    "/art/bechukotai-land-sabbath-rest-teshuvah.jpg": "Awakening from Indifference (Keri) & The Land's Sabbatical Rest · Bechukotai",
    "/art/bechukotai-remembering-covenant-exile-hope.jpg": "'I Will Remember My Covenant' — Never Forsaken in Exile (Af Gam Zot) · Bechukotai",
    "/art/bechukotai-hekdesh-dedicating-home-field-sanctuary.jpg": "Hekdesh — Dedicating Homes & Ancestral Fields to the Sanctuary (Lev 27:14–16) · Bechukotai",
    "/art/bechukotai-erchin-sacred-value-every-soul.jpg": "Erchin — The Intrinsic Sacred Value of Every Human Being (Lev 27) · Bechukotai",
    "/art/bamidbar-twelve-tribal-banners-encampment.jpg": "Ish Al Diglo — Twelve Tribal Banners Encamped Around the Mishkan · Bamidbar",
    "/art/bamidbar-tribe-of-levi-guardians-mishkan.jpg": "Tribe of Levi — Guardians of the Mishkan & Counted from One Month Old (Num 3) · Bamidbar",
    "/art/naso-birkat-kohanim-priestly-blessing.jpg": "Birkat Kohanim — The Threefold Priestly Blessing of Peace (Shalom) · Nasso",
    "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg": "Beha'alotcha — Aaron Kindling the 7-Branch Menorah & Two Silver Trumpets · Beha'alotcha",
    "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg": "Valley of Eshkol — Caleb & Joshua Carrying the Giant Grape Cluster & Tekhelet Tzitzit · Sh'lach",
    "/art/korach-aarons-blossoming-almond-staff.jpg": "Mateh Aharon — Aaron's Blossoming Almond Staff of Humble Leadership · Korach",
    "/art/chukat-song-of-the-well-miriam-spring.jpg": "Ali Be'er — The Song of the Well & Miriam's Miraculous Desert Spring · Chukat",
    "/art/chukat-aaron-mount-hor-eleazar-peace.jpg": "Mount Hor — Passing the Priestly Mantle from Aaron to Eleazar & Honoring the Pursuer of Peace · Chukat",
    "/art/chukat-zot-hatorah-tent-of-wisdom-arnon.jpg": "'Zot HaTorah' — Tent of Dedicated Wisdom, Valleys of Arnon & The Leaders' Well · Chukat",
    "/art/balak-mah-tovu-tents-of-jacob.jpg": "Mah Tovu Ohalecha Yaakov — The Goodly Tents & Sanctuaries of Israel · Balak",
    "/art/balak-narrow-vineyard-path-humble-speech.jpg": "The Narrow Vineyard Path, Compassion for Creation & Humbled Speech · Balak",
    "/art/balak-gardens-riverside-cedars-star-jacob.jpg": "Gardens Beside a River, Cedars Beside Water & The Star of Jacob (Num 24:6–17) · Balak",
    "/art/pinchas-daughters-zelophehad-justice.jpg": "Ken Benot Tzelofchad Dovrot — Five Wise Sisters Advocating for Eretz Yisrael · Pinchas",
    "/art/matot-sacred-word-keeping-promises.jpg": "Lo Yachel Devaro — Keeping One's Sacred Word & Mutual Responsibility (Arvut) · Matot",
    "/art/masei-forty-two-journeys-cities-of-refuge.jpg": "Eleh Masei — Forty-Two Journeys & the Welcoming City of Refuge · Chazak Sefer Bamidbar",
    "/art/masei-father-child-remembering-wilderness-stations.jpg": "Remembering Every Station of the 42 Journeys — Rashi's Father & Child Parable · Masei",
    "/art/masei-levite-teaching-cities-open-gates-refuge.jpg": "48 Levite Teaching Cities, Open Greenbelts & Welcoming Sanctuary of Refuge (Num 35) · Masei",
    "/art/devarim-moses-farewell-teaching-jordan.jpg": "Eleh HaDevarim — Moses's Loving Farewell Discourse Overlooking the Jordan · Devarim",
    "/art/devarim-carried-like-father-child-seir-provision.jpg": "'As a Father Carries His Child', Honest Trade Passing Seir & 'You Lacked Nothing' · Devarim",
    "/art/devarim-shabbat-chazon-vision-rebuilding-love.jpg": "Shabbat Chazon — Rebuilding Jerusalem Through Ahavat Yisrael, Tzedakah & Vision · Devarim",
    "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg": "Shema Yisrael — Tefillin, Slanted Mezuzah & Teaching Our Children · Vaetchanan",
    "/art/vaetchanan-nachamu-comfort-neighbor-peace.jpg": "Shabbat Nachamu — Comforting Jerusalem & Rejoicing in a Neighbor's Blessing · Vaetchanan",
    "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg": "Shivat HaMinim & Birkat HaMazon — Seven Species & Grace After Meals · Eikev",
    "/art/reeh-open-hand-tzedakah-festival-joy.jpg": "Patoach Tiftach — Open-Handed Tzedakah & Shared Festival Joy · Re'eh",
    "/art/shoftim-tzedek-tzedek-tirdof-city-gates.jpg": "Tzedek, Tzedek Tirdof — Impartial Courts of Justice at Every City Gate · Shoftim",
    "/art/ki-teitzei-hashavat-aveidah-returning-lost-sheep.jpg": "Hashavat Aveidah — Returning a Lost Lamb, Mother Bird & Roof Parapet · Ki Teitzei",
    "/art/ki-tavo-bikkurim-joyful-procession-jerusalem.jpg": "Mitzvat Bikkurim — Joyful First-Fruits Procession Ascending to Jerusalem · Ki Tavo",
    "/art/nitzavim-all-israel-standing-together-choose-life.jpg": "Atem Nitzavim Hayom Kulchem — All Israel Standing United & 'Choose Life!' · Nitzavim",
    "/art/nitzavim-lo-bashamayim-torah-close-heart.jpg": "'Lo BaShamayim Hi' — Torah Is Very Close to You, in Your Mouth & Heart (Tanya) · Nitzavim",
    "/art/nitzavim-ingathering-ends-of-heaven-teshuvah.jpg": "VeShavta Ad Hashem — Teshuvah & Joyful Ingathering from the Ends of Heaven · Nitzavim",
    "/art/nitzavim-selichot-elul-dawn-open-heart.jpg": "Elul Selichot Dawn — Opening the Heart & 'The King Is in the Field' · Nitzavim / Vayeilech",
    "/art/vayeilech-hakhel-writing-torah-scroll-generation.jpg": "Hakhel & the 613th Mitzvah — Assembling Every Generation & Writing a Sefer Torah · Vayeilech",
    "/art/haazinu-song-of-heaven-earth-rain-dew.jpg": "Ha'Azinu — Moses's Song of Heaven & Earth, Gentle Dew & Eagle's Wings · Ha'Azinu",
    "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg": "Aseret Yemei Teshuvah — Reconciliation, Mercy & Returning With Whole Heart · Ha'Azinu",
    "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg": "Simchat Torah & V'Zot HaBerachah — Dancing in Joy & Beginning Genesis Anew · Simchat Torah",
    "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg": "Chatan Torah & Chatan Bereshit — Rolling Immediately Back to Genesis & Kol HaNe'arim · V'Zot HaBerachah",
    "/art/chayei-sara-rebecca-kindness-well-camels.jpg": "Rebecca's Unprompted Kindness (Chesed) at the Well of Aram Naharaim · Chayei Sara",
    "/art/chayei-sara-eliezer-faithful-mission-hospitality-haran.jpg": "Faithful Eliezer's Integrity — 'I Will Not Eat Until I Have Spoken My Mission' (Gen 24) · Chayei Sara",
    "/art/toldot-isaac-wells-of-peace-rechovot.jpg": "Rechovot — Isaac Reopening Abraham's Wells & Choosing Peace Over Strife · Toldot",
    "/art/chanukah-window-menorah.jpg": "Pirsumei Nisa — The Chanukah Menorah Illuminating the Winter Night · Chanukah",
    "/art/shabbat-lights-peace.jpg": "Shalom Bayit — Two Candles (Zachor & Shamor) & Lechem Mishneh · Shabbat",
    "/art/joseph-egypt.jpg": "Joseph's Dreams & Wisdom in Egypt · Vayeshev & Miketz",
    "/art/burning-bush.jpg": "The Burning Bush at Mount Horeb · Shemot",
    "/art/exodus-sea.jpg": "Crossing the Sea of Reeds · Beshalach",
    "/art/passover-seder-table.jpg": "The Illuminated Passover Seder Table & Four Cups · Pesach",
    "/art/sinai-tablets.jpg": "The Revelation at Mount Sinai · Yitro",
    "/art/mishkan-tabernacle.jpg": "The Desert Tabernacle (Mishkan) at Twilight · Terumah & Pekudei",
    "/art/sukkot-arba-minim.jpg": "Golden Etrog, Lulav & Starlit Sukkah · Sukkot",
    "/art/promised-land.jpg": "Entering the Promised Land of Israel · Bamidbar & Devarim",
    "/art/jerusalem-scroll.jpg": "The Sacred Torah Scroll & Jerusalem Light",
    "/art/ruth-harvest.jpg": "Ruth & Boaz in the Golden Fields of Bethlehem · Megillat Ruth",
    "/art/david-harp.jpg": "King David's Harp & the Songs of Psalms · Tehillim",
    "/art/solomon-temple.jpg": "King Solomon's Temple in Jerusalem · Beit HaMikdash",
    "/art/elijah-horeb.jpg": "Elijah & the Still Small Voice at Mount Horeb · Melachim",
    "/art/esther-shushan.jpg": "Queen Esther & the Miracle of Shushan · Purim",
    "/art/jonah-sea.jpg": "Jonah & the Stormy Mediterranean Sea · Sefer Yonah",
    "/art/chanukah-menorah.jpg": "The Golden Chanukah Menorah & Miracle of Oil · Kislev",
    "/art/shabbat-table-candles.jpg": "Shabbat Sanctuary Table at Jerusalem Twilight · Shabbat Shalom",
    "/art/sacred-symbols.jpg": "Sacred Symbols of Israel · Light, Torah & Heritage",
}

# Guaranteed 7 DISTINCT day-by-day story paintings for key Parashiyot (Sun=0 .. Sat=6)
PARASHA_STORY_ARTS = {
    "bereshit": ("/art/creation-shabbat.jpg", "/art/bereshit-garden-of-eden-four-rivers-stewardship.jpg", "/art/promised-land.jpg", "/art/canaan-olive-groves.jpg", "/art/jordan-valley-dawn.jpg", "/art/bereshit-noah-found-grace-shabbat-blessing.jpg", "/art/shabbat-table-candles.jpg"),
    "noach": ("/art/noah-rainbow.jpg", "/art/galilee-kinneret-stars.jpg", "/art/creation-shabbat.jpg", "/art/noach-seven-noahide-laws-stewardship-ararat.jpg", "/art/promised-land.jpg", "/art/noach-shem-ever-seventy-nations-shinar.jpg", "/art/shabbat-table-candles.jpg"),
    "lech-lecha": ("/art/lech-lecha-journey-from-haran-souls-canaan.jpg", "/art/promised-land.jpg", "/art/bethel-altar-stones.jpg", "/art/hebron-oaks-mamre.jpg", "/art/canaan-olive-groves.jpg", "/art/lech-lecha-covenant-new-names-beer-lachai-roi.jpg", "/art/shabbat-table-candles.jpg"),
    "vayera": ("/art/akedah-moriah.jpg", "/art/vayera-abraham-plea-mercy-justice-hebron.jpg", "/art/hebron-oaks-mamre.jpg", "/art/bethel-altar-stones.jpg", "/art/promised-land.jpg", "/art/vayera-beer-sheva-covenant-peace-eshel-inn.jpg", "/art/shabbat-table-candles.jpg"),
    "vayetzei": ("/art/jacobs-ladder.jpg", "/art/rachel-well-haran.jpg", "/art/jacob-camp-night.jpg", "/art/bethel-altar-stones.jpg", "/art/jordan-valley-dawn.jpg", "/art/canaan-olive-groves.jpg", "/art/shabbat-table-candles.jpg"),
    "vayishlach": (
        "/art/esau-riders-horizon.jpg",     # Sun · 1st Aliyah: Messengers & news of Esau approaching from Seir
        "/art/jacob-gifts-caravan.jpg",     # Mon · 2nd Aliyah: Caravan of gifts & crossing the Jabbok at night
        "/art/jacob-angel-dawn.jpg",        # Tue · 3rd Aliyah: Peniel at dawn after wrestling the angel
        "/art/jacob-esau-reunion.jpg",      # Wed · 4th Aliyah: Peaceful reunion & Shechem
        "/art/bethel-altar-stones.jpg",     # Thu · 5th Aliyah: Returning to Bethel & anointing the pillar
        "/art/rachel-road-bethlehem.jpg",   # Fri · 6th Aliyah: Road to Bethlehem & Matzevah
        "/art/shabbat-table-candles.jpg",   # Sat · 7th Aliyah / Shabbat Sanctuary Crown
    ),
    "vayeshev": (
        "/art/vayeshev-sheaves-stars.jpg",           # Sun · 1st Aliyah: Joseph's twin dreams of sheaves & stars
        "/art/joseph-coat-shechem.jpg",              # Mon · 2nd Aliyah: Tunic of colors & seeking brothers in Shechem
        "/art/joseph-pit-caravan.jpg",               # Tue · 3rd Aliyah: The dry cistern, 20 silver coins & spice caravan
        "/art/judah-tamar-signet-staff.jpg",         # Wed · 4th Aliyah: Judah & Tamar — signet, cord & staff of truth
        "/art/potiphar-house-integrity.jpg",         # Thu · 5th Aliyah: Joseph's moral courage in Potiphar's house
        "/art/joseph-prison-dreams.jpg",             # Fri · 6th Aliyah: Sunlight in prison — cupbearer & baker dreams
        "/art/chanukah-window-menorah.jpg",          # Sat · 7th Aliyah / Pre-Chanukah Shabbat light
    ),
    "miketz": (
        "/art/pharaoh-nile-grain-dreams.jpg",        # Sun · 1st Aliyah: Pharaoh's dreams of cows & ears by the Nile
        "/art/joseph-egypt.jpg",                     # Mon · 2nd Aliyah: Joseph interprets & receives Pharaoh's signet
        "/art/joseph-granaries-famine.jpg",          # Tue · 3rd Aliyah: Royal granaries & famine caravans to Egypt
        "/art/joseph-brothers-grain-sacks.jpg",      # Wed · 4th Aliyah: Brothers bow in Egypt & silver in grain sacks
        "/art/chanukah-window-menorah.jpg",          # Thu · 5th Aliyah / Chanukah: Light in winter & Judah's pledge
        "/art/chanukah-menorah.jpg",                 # Fri · 6th Aliyah / Erev Shabbat Chanukah: Returning with Benjamin
        "/art/benjamin-silver-goblet-sack.jpg",      # Sat · 7th Aliyah: The silver goblet & brotherhood tested
    ),
    "vayigash": (
        "/art/judah-pleads-before-joseph.jpg",       # Sun · 1st Aliyah: Judah steps forward to plead for Benjamin
        "/art/joseph-reveals-ani-yosef.jpg",         # Mon · 2nd Aliyah: 'Ani Yosef!' Joseph reveals himself & forgives
        "/art/pharaoh-wagons-jacob-hebron.jpg",      # Tue · 3rd Aliyah: Pharaoh's royal wagons (Agalot) revive Jacob
        "/art/vayigash-seventy-souls-beersheba-egypt.jpg", # Wed · 4th Aliyah: Seventy souls depart Beersheba beneath covenant promise
        "/art/jacob-joseph-reunion-goshen.jpg",      # Thu · 5th Aliyah: Joseph harnesses chariot & embraces Jacob in Goshen
        "/art/vayigash-jacob-blessing-pharaoh-nile.jpg", # Fri · 6th Aliyah: Elderly Jacob blesses Pharaoh & ends the famine
        "/art/shabbat-lights-peace.jpg",             # Sat · 7th Aliyah: Israel settles securely in Goshen & Shabbat peace
    ),
    "vayechi": (
        "/art/jacob-joseph-reunion-goshen.jpg",                # Sun · 1st Aliyah: Jacob's 17 serene years in Goshen & oath to Joseph
        "/art/jacob-blessing-ephraim-menashe.jpg",             # Mon · 2nd Aliyah: Crossing hands to bless Ephraim & Menashe
        "/art/jacob-blessing-twelve-tribes.jpg",               # Tue · 3rd Aliyah: Gathering all twelve sons & Judah's lion blessing
        "/art/vayechi-issachar-zebulun-ben-porat-yosef.jpg",   # Wed · 4th Aliyah: Zebulun & Issachar partnership & Ben Porat Yosef by the spring
        "/art/vayechi-joseph-comforts-brothers-forgiveness.jpg", # Thu · 5th Aliyah: Joseph comforts & forgives his brothers ('G-d meant it for good')
        "/art/hebron-machpelah-procession.jpg",                # Fri · 6th Aliyah: Solemn procession ascending to Cave of Machpelah
        "/art/vayechi-joseph-pakod-yifkod-chazak.jpg",         # Sat · 7th Aliyah: Joseph's 4th generation, Pakod Yifkod & Chazak Chazak VeNitchazek!
    ),
    "shemot": (
        "/art/egypt-bondage-pithom-ramses.jpg",      # Sun · 1st Aliyah: Bondage of Pithom & Ramses & midwives Shifrah & Puah
        "/art/moses-basket-nile-reeds.jpg",          # Mon · 2nd Aliyah: Baby Moses in the papyrus basket & Miriam's watch
        "/art/burning-bush.jpg",                     # Tue · 3rd Aliyah: Moses in Midian & the Burning Bush at Mount Horeb
        "/art/moses-staff-serpent-horeb.jpg",        # Wed · 4th Aliyah: Divine commission & shepherd's staff turned serpent
        "/art/shemot-moses-aaron-reunion-horeb.jpg", # Thu · 5th Aliyah: Aaron & Moses meeting at Mount Horeb with unjealous joy
        "/art/moses-aaron-before-pharaoh.jpg",       # Fri · 6th Aliyah: 'Let My People Go!' — Moses & Aaron before Pharaoh
        "/art/shabbat-table-candles.jpg",            # Sat · 7th Aliyah: Shabbat Shemot — Promise of Redemption
    ),
    "vaera": (
        "/art/vaera-four-expressions-redemption.jpg", # Sun · 1st Aliyah: Four Expressions of Redemption (Arba Leshonot Geulah) & Four Seder Cups
        "/art/moses-aaron-before-pharaoh.jpg",       # Mon · 2nd Aliyah: Moses & Aaron commissioned before Pharaoh
        "/art/vaera-nile-waters-blood.jpg",          # Tue · 3rd Aliyah: Aaron strikes the Nile — Blood & Hakarat HaTov
        "/art/moses-staff-serpent-horeb.jpg",        # Wed · 4th Aliyah: Plagues of Frogs & Lice — 'Finger of G-d'
        "/art/vaera-goshen-light-distinction.jpg",   # Thu · 5th Aliyah: Goshen spared (Haflayah) — Peace in the storm
        "/art/egypt-bondage-pithom-ramses.jpg",      # Fri · 6th Aliyah: Sixth plague & endurance of Israel under bondage before hail
        "/art/vaera-hail-fire-ice-egypt.jpg",        # Sat · 7th Aliyah: Fire inside ice — Seventh Plague of Hail
    ),
    "bo": (
        "/art/moses-aaron-before-pharaoh.jpg",       # Sun · 1st Aliyah: 'Come to Pharaoh' — Warning of the Eighth Plague
        "/art/bo-darkness-light-goshen.jpg",         # Mon · 2nd Aliyah: Ninth Plague of Darkness — Light in every dwelling
        "/art/bo-kiddush-hachodesh-new-moon.jpg",    # Tue · 3rd Aliyah: 'This Month Shall Be for You' — First Mitzvah (New Moon)
        "/art/passover-seder-table.jpg",             # Wed · 4th Aliyah: The Night of Watching — Pesach, Matzah & Maror
        "/art/bo-exodus-egypt-dawn.jpg",             # Thu · 5th Aliyah: Yetziat Mitzrayim — Exodus from Egypt at dawn
        "/art/vaera-goshen-light-distinction.jpg",            # Fri · 6th Aliyah: 'Night of Guarding for All Generations'
        "/art/bo-vehigadeta-levincha-tefillin-heritage.jpg",  # Sat · 7th Aliyah: 'Tell Your Child on That Day' — Tefillin & Heritage
    ),
    "beshalach": (
        "/art/bo-exodus-egypt-dawn.jpg",             # Sun · 1st Aliyah: Pillar of Cloud & Pillar of Fire leading Israel out
        "/art/exodus-sea.jpg",                       # Mon · 2nd Aliyah: Splitting of the Sea of Reeds (Kriat Yam Suf)
        "/art/beshalach-song-of-the-sea.jpg",                   # Tue · 3rd Aliyah: Shirat HaYam — Song of the Sea & Miriam's Timbrels
        "/art/beshalach-elim-twelve-springs-seventy-palms.jpg", # Wed · 4th Aliyah: Marah's sweetened waters & Elim's 12 springs & 70 palms
        "/art/beshalach-manna-wilderness-dawn.jpg",             # Thu · 5th Aliyah: Bread from Heaven — Manna resting on morning dew
        "/art/shabbat-table-candles.jpg",            # Fri · 6th Aliyah: Double portion of Manna & the Gift of Shabbat (Lechem Mishneh)
        "/art/beshalach-water-from-rock-horeb.jpg",  # Sat · 7th Aliyah: Living Water from the Rock at Horeb & Shabbat Shirah
    ),
    "yitro": (
        "/art/yitro-jethro-moses-reunion-meal.jpg",  # Sun · 1st Aliyah: Vayishma Yitro — Moses honoring Jethro, family reunion & fellowship meal
        "/art/yitro-counsel-judges-tents.jpg",              # Mon · 2nd Aliyah: Jethro's counsel — delegating courts of truth
        "/art/yitro-kingdom-of-priests-eagles-wings.jpg",   # Tue · 3rd Aliyah: 'A Kingdom of Priests & a Holy Nation' · On Eagles' Wings
        "/art/yitro-encampment-mount-sinai.jpg",            # Wed · 4th Aliyah: K'Ish Echad B'Lev Echad — Encamped in unity at Sinai
        "/art/yitro-matan-torah-sinai-shofar.jpg",   # Thu · 5th Aliyah: Matan Torah — Thunder, Shofar & awe at Mount Sinai
        "/art/sinai-tablets.jpg",                    # Fri · 6th Aliyah: The Ten Commandments (Aseret HaDibrot)
        "/art/shabbat-table-candles.jpg",            # Sat · 7th Aliyah: 'Remember the Shabbat Day to Keep It Holy'
    ),
    "mishpatim": (
        "/art/mishpatim-shulchan-aruch-dignity-table.jpg",   # Sun · 1st Aliyah: KeShulchan Aruch — Ethical laws of worker dignity & honoring parents
        "/art/mishpatim-city-gate-healing-safeguard.jpg",     # Mon · 2nd Aliyah: Verapo Yerapei (healing), city-gate peace & covering the open pit
        "/art/mishpatim-faithful-guardian-stewardship.jpg",   # Tue · 3rd Aliyah: Faithful guardianship (Shomrim) & protecting a neighbor's harvest
        "/art/mishpatim-compassion-cloak-sunset.jpg",# Wed · 4th Aliyah: Compassion for stranger/widow & returning a cloak before sunset
        "/art/mishpatim-helping-burdened-donkey.jpg",# Thu · 5th Aliyah: Helping unload even a rival's donkey & pursuing truth
        "/art/mishpatim-shemittah-shalosh-regalim-bikkurim.jpg", # Fri · 6th Aliyah: Shemittah open-gate sharing, Sabbath rest & First Fruits
        "/art/mishpatim-naaseh-venishma-covenant-sinai.jpg",     # Sat · 7th Aliyah: Na'aseh VeNishma — Covenant at Mount Sinai & 12 Pillars
    ),
    "terumah": (
        "/art/terumah-willing-heart-gifts.jpg",     # Sun · 1st Aliyah: Gifts of a willing heart — gold, tekhelet, crimson & acacia
        "/art/terumah-golden-ark-shulchan.jpg",     # Mon · 2nd Aliyah: The Golden Ark of the Covenant & Table of Twelve Showbreads
        "/art/terumah-seven-branch-menorah.jpg",    # Tue · 3rd Aliyah: The Seven-Branched Pure-Gold Menorah hammered from one ingot
        "/art/mishkan-tabernacle.jpg",              # Wed · 4th Aliyah: Woven Tapestries & Acacia Beams of the Desert Mishkan
        "/art/solomon-temple.jpg",                           # Thu · 5th Aliyah: The Eternal Sanctuary Blueprint — From Mishkan to Jerusalem
        "/art/terumah-courtyard-altar-linen-hangings.jpg",   # Fri · 6th Aliyah: Copper Courtyard Altar, Stepless Ramp & Silver-Hooked Linen Hangings
        "/art/shabbat-table-candles.jpg",           # Sat · 7th Aliyah: 'Make Me a Sanctuary That I May Dwell Within Them' · Shabbat Terumah
    ),
    "tetzaveh": (
        "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg",     # Sun · 1st Aliyah: Pure pressed olive oil (Shemen Zayit Zach) for the Perpetual Flame
        "/art/terumah-seven-branch-menorah.jpg",          # Mon · 2nd Aliyah: Aaron & his sons kindling the Ner Tamid from evening to morning
        "/art/tetzaveh-choshen-breastplate-vestments.jpg",# Tue · 3rd Aliyah: Sacred Vestments — Choshen of 12 Gemstones, Efod, Tzitz & Me'il
        "/art/mishkan-tabernacle.jpg",                    # Wed · 4th Aliyah: Linen tunics, sash & sanctifying the Kohanim in the Mishkan
        "/art/terumah-golden-ark-shulchan.jpg",           # Thu · 5th Aliyah: Seven days of inauguration (Miluim) & dwelling of the Shechinah
        "/art/shabbat-table-candles.jpg",                 # Fri · 6th Aliyah: Daily Tamid offerings & preparing the Sanctuary for Shabbat
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg", # Sat · 7th Aliyah: The Golden Incense Altar (Mizbeach HaKetoret) & fragrant prayer
    ),
    "ki-tisa": (
        "/art/ki-tisa-half-shekel-equal-unity.jpg",              # Sun · 1st Aliyah: Machatzit HaShekel — Equal silver half-shekel census
        "/art/ki-tisa-copper-laver-mirrors.jpg",                 # Mon · 2nd Aliyah: Bronze Laver (Kiyor), anointing oil & Bezalel's wisdom
        "/art/shabbat-table-candles.jpg",                        # Tue · 3rd Aliyah: VeShamru — Keeping Shabbat as an eternal sign of the Covenant
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",        # Wed · 4th Aliyah: Sacred incense spices & Moses interceding for Israel
        "/art/ki-tisa-ohel-moed-seekers-joshua.jpg",             # Thu · 5th Aliyah: Tent of Meeting outside the camp, seekers & young Joshua
        "/art/sinai-tablets.jpg",                                # Fri · 6th Aliyah: Ascending Sinai anew & the Covenant of Torah
        "/art/ki-tisa-second-tablets-thirteen-attributes.jpg",   # Sat · 7th Aliyah: Second Tablets (Luchot Sheniyot) & Thirteen Attributes of Mercy
    ),
    "vayakhel": (
        "/art/shabbat-table-candles.jpg",                        # Sun · 1st Aliyah: Assembling Israel & Primacy of Shabbat before building
        "/art/terumah-willing-heart-gifts.jpg",                  # Mon · 2nd Aliyah: Every generous heart brings gold, tekhelet & acacia
        "/art/vayakhel-wise-hearted-artisans-weaving.jpg",       # Tue · 3rd Aliyah: Wise-hearted women weaving & 'More Than Enough!' (Dayam)
        "/art/terumah-golden-ark-shulchan.jpg",                  # Wed · 4th Aliyah: Bezalel crafts the Ark of the Covenant & Table of Showbread
        "/art/terumah-seven-branch-menorah.jpg",                 # Thu · 5th Aliyah: Hammering the Seven-Branched Menorah & Golden Incense Altar
        "/art/ki-tisa-copper-laver-mirrors.jpg",                 # Fri · 6th Aliyah: Bronze Courtyard Altar & Copper Laver from women's mirrors
        "/art/mishkan-tabernacle.jpg",                           # Sat · 7th Aliyah: Courtyard linen hangings & sacred vessels complete · Shabbat Vayakhel
    ),
    "pekudei": (
        "/art/pekudei-mishkan-accounting-moses-blessing.jpg",    # Sun · 1st Aliyah: Eleh Pekudei — Transparent public audit & 100 silver sockets
        "/art/tetzaveh-choshen-breastplate-vestments.jpg",       # Mon · 2nd Aliyah: Crafting the High Priest's Efod & 12-gemstone Choshen
        "/art/terumah-willing-heart-gifts.jpg",                  # Tue · 3rd Aliyah: Robe of Tekhelet with bells & pomegranates & pure-gold Tzitz
        "/art/mishkan-tabernacle.jpg",                           # Wed · 4th Aliyah: Presenting all completed work to Moses & Moses's blessing
        "/art/terumah-golden-ark-shulchan.jpg",                  # Thu · 5th Aliyah: Erecting the Mishkan on Rosh Chodesh Nisan & placing the Ark
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",        # Fri · 6th Aliyah: Kindling the perpetual Menorah & fragrant Ketoret incense
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",    # Sat · 7th Aliyah: Cloud of Glory fills the Mishkan — Chazak Chazak VeNitchazek!
    ),
    "vayikra": (
        "/art/vayikra-humble-call-ohel-moed.jpg",                # Sun · 1st Aliyah: Vayikra — Affectionate call & Small Aleph of humility
        "/art/mishkan-tabernacle.jpg",                           # Mon · 2nd Aliyah: Voluntary Olah offerings & drawing close (LeHakriv)
        "/art/vayikra-humble-minchah-flour-offering.jpg",        # Tue · 3rd Aliyah: Poor person's flour offering (Minchah) & Covenant of Salt
        "/art/solomon-temple.jpg",                               # Wed · 4th Aliyah: Peace offerings (Shelamim) & rejoicing together
        "/art/vayikra-ashrei-humble-leader-accountability.jpg",  # Thu · 5th Aliyah: Ashrei HaDor — Accountability of leaders & humble introspection
        "/art/shabbat-table-candles.jpg",                        # Fri · 6th Aliyah: Honest testimony, restitution & peace between neighbors
        "/art/vayikra-children-learning-torat-kohanim.jpg",      # Sat · 7th Aliyah: 'Let the Pure Study Purity' — Teaching children from Vayikra
    ),
    "tzav": (
        "/art/tzav-perpetual-fire-esh-tamid.jpg",                # Sun · 1st Aliyah: Esh Tamid — Perpetual Altar Fire & Terumat HaDeshen
        "/art/esther-shushan.jpg",                               # Mon · 2nd Aliyah (Fast of Esther / Erev Purim): Queen Esther's courage & devotion
        "/art/purim-megillah-mishloach-manot-joy.jpg",           # Tue · 3rd Aliyah (PURIM 5787): Megillah, Mishloach Manot & Matanot LaEvyonim
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",         # Wed · 4th Aliyah (Shushan Purim): Korban Todah — Thanksgiving Feast of Forty Loaves
        "/art/vayikra-humble-minchah-flour-offering.jpg",        # Thu · 5th Aliyah: Daily Minchah offerings & honoring every sincere gift
        "/art/tetzaveh-choshen-breastplate-vestments.jpg",       # Fri · 6th Aliyah: Inauguration of Aaron & Sons (Miluim) in Sacred Vestments
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Seven Days of Dedication & Sanctuary Peace · Shabbat Tzav
    ),
    "shmini": (
        "/art/shemini-aaron-moses-blessing-israel.jpg",          # Sun · 1st Aliyah: Yom HaShemini — Eighth Day & Aaron and Moses blessing Israel
        "/art/tzav-perpetual-fire-esh-tamid.jpg",                # Mon · 2nd Aliyah: Inaugural offerings & Heavenly fire upon the Altar
        "/art/vayikra-humble-call-ohel-moed.jpg",                # Tue · 3rd Aliyah: Reverence in the Sanctuary & Vayidom Aharon (Dignified Silence)
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",        # Wed · 4th Aliyah: Distinguishing between sacred & ordinary (Lehavdil)
        "/art/mishkan-tabernacle.jpg",                           # Thu · 5th Aliyah: Moses honoring Aaron's wisdom & humility in Halachah
        "/art/shemini-kosher-table-holiness-daily-life.jpg",     # Fri · 6th Aliyah: Kashrut — Fins & Scales, Netilat Yadayim & Sanctifying Every Meal
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 'Sanctify Yourselves and Be Holy' · Shabbat Parashat Shemini
    ),
    "shemini": (
        "/art/shemini-aaron-moses-blessing-israel.jpg",
        "/art/tzav-perpetual-fire-esh-tamid.jpg",
        "/art/vayikra-humble-call-ohel-moed.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/mishkan-tabernacle.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "tazria": (
        "/art/tazria-brit-milah-joyful-welcome.jpg",             # Sun · 1st Aliyah: Welcoming new life & Eighth-Day Covenant (Brit Milah)
        "/art/vayikra-children-learning-torat-kohanim.jpg",      # Mon · 2nd Aliyah: Nurturing pure children & generations of Torah
        "/art/shemini-aaron-moses-blessing-israel.jpg",          # Tue · 3rd Aliyah: Priestly care, compassion & judging favorably
        "/art/metzora-guarding-speech-clean-words.jpg",          # Wed · 4th Aliyah: Shmirat HaLashon — Guarding kind speech protects community
        "/art/tazria-kohen-compassion-reflection.jpg",           # Thu · 5th Aliyah: The Kohen's compassionate gaze & gentle spiritual reflection
        "/art/tazria-garments-of-soul-renewal-linen.jpg",        # Fri · 6th Aliyah: Garments of the soul (Thought, Speech & Action) & compassionate renewal (Lev 13:45-52)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Peaceful Home (Shalom Bayit) · Shabbat Parashat Tazria
    ),
    "metzora": (
        "/art/metzora-guarding-speech-clean-words.jpg",          # Sun · 1st Aliyah: Songbird set free, cedar & humble hyssop (Shmirat HaLashon)
        "/art/ki-tisa-copper-laver-mirrors.jpg",                 # Mon · 2nd Aliyah: Living waters (Mayim Chayim) & fresh spiritual beginnings
        "/art/vayikra-humble-minchah-flour-offering.jpg",        # Tue · 3rd Aliyah: Scaled offering within one's means — equal dignity for all
        "/art/shemini-kosher-table-holiness-daily-life.jpg",     # Wed · 4th Aliyah: Sanctifying daily life & making our home a sanctuary
        "/art/metzora-hidden-treasures-land-israel.jpg",         # Thu · 5th Aliyah: Entering the Land & Rashi's hidden treasures in Israel's stones
        "/art/shabbat-lights-peace.jpg",                         # Fri · 6th Aliyah: Shalom Bayit — Harmony & kindness in every home
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Renewed purity & joyful return · Shabbat Parashat Metzora
    ),
    "achrei-mot": (
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",    # Sun · 1st Aliyah: Yom Kippur service — High Priest in pure white linen (Bigdei Lavan)
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",        # Mon · 2nd Aliyah: Fragrant Ketoret incense & heartfelt prayer for Israel
        "/art/yom-kippur-white-ark.jpg",                         # Tue · 3rd Aliyah: 'Before G-d You Shall Be Pure' — Complete Yom Kippur atonement
        "/art/bo-exodus-egypt-dawn.jpg",                         # Wed · 4th Aliyah (Erev Pesach 5787): Preparing for the Festival of Freedom
        "/art/passover-seder-table.jpg",                         # Thu · 5th Aliyah (1st Day Pesach 5787 · 15 Nisan): Illuminated Seder Table & Four Cups
        "/art/exodus-sea.jpg",                                   # Fri · 6th Aliyah (2nd Day Pesach): Crossing the Sea & Songs of Redemption
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah (Shabbat Chol HaMoed): 'You Shall Live By Them' (VeChai Bahem)
    ),
    "acharei-mot": (
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/bo-exodus-egypt-dawn.jpg",
        "/art/passover-seder-table.jpg",
        "/art/exodus-sea.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "kedoshim": (
        "/art/kedoshim-peah-corner-harvest-chesed.jpg",          # Sun · 1st Aliyah: Pe'ah & Leket — Leaving the golden corner of the field in dignity
        "/art/shabbat-lights-peace.jpg",                         # Mon · 2nd Aliyah: Revering mother & father and keeping Shabbat (Lev 19:3)
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg", # Tue · 3rd Aliyah: 'Love Your Neighbor as Yourself', Rising for Elders & Just Scales
        "/art/mishpatim-compassion-cloak-sunset.jpg",            # Wed · 4th Aliyah: Fair wages before sunset, protecting the vulnerable & honesty
        "/art/kedoshim-planting-trees-generations-neta-revai.jpg", # Thu · 5th Aliyah: Planting fruit trees for future generations (Orlah & Neta Revai)
        "/art/shemini-kosher-table-holiness-daily-life.jpg",     # Fri · 6th Aliyah: 'You Shall Be Holy' — Turning everyday ethics into a sanctuary
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 'You Shall Be Holy, For I Am Holy' · Shabbat Parashat Kedoshim
    ),
    "emor": (
        "/art/shemini-aaron-moses-blessing-israel.jpg",          # Sun · 1st Aliyah: Holiness & leadership standards of the Kohanim (Lev 21)
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",         # Mon · 2nd Aliyah: Compassion for creatures, gratitude & Kiddush Hashem (Lev 22)
        "/art/emor-sacred-festivals-omer-counting.jpg",          # Tue · 3rd Aliyah: Mo'adei Hashem — The complete festival cycle & Counting the Omer
        "/art/shavuot-bikkurim-basket.jpg",                      # Wed · 4th Aliyah: Counting 49 days from Pesach to Shavuot (Sefirat HaOmer)
        "/art/sukkot-arba-minim.jpg",                            # Thu · 5th Aliyah: Dwelling in the Sukkah & unity of the Four Species (Arba Minim)
        "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg",            # Fri · 6th Aliyah: Pure pressed olive oil for the Ner Tamid & Twelve Showbreads (Lev 24)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Shabbat — Crown of all Sacred Festivals · Shabbat Emor
    ),
    "behar": (
        "/art/behar-shemittah-yovel-shofar-liberty.jpg",         # Sun · 1st Aliyah: Shemittah & Yovel — Sabbath of the Land & Jubilee Shofar of Liberty
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg", # Mon · 2nd Aliyah: Honest commerce & never hurting another with words (Ona'at Devarim)
        "/art/behar-sixth-year-triple-harvest-trust.jpg",        # Tue · 3rd Aliyah: Sixth-year triple harvest & trusting Heaven in the Land of Israel
        "/art/kedoshim-peah-corner-harvest-chesed.jpg",          # Wed · 4th Aliyah: Redeeming ancestral heritage & lifting up struggling families
        "/art/mishpatim-compassion-cloak-sunset.jpg",            # Thu · 5th Aliyah: Interest-free loans (Gemach) & strengthening a neighbor before they fall
        "/art/behar-avodai-hem-spiritual-liberty.jpg",           # Fri · 6th Aliyah: 'For Unto Me Are Israel Servants' — True spiritual liberty & reunion
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Keeping Shabbat & revering the Sanctuary · Shabbat Behar
    ),
    "bechukotai": (
        "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg", # Sun · 1st Aliyah: Im Bechukotai Telechu — Gentle seasonal rain & peace in the land
        "/art/bechukotai-threshing-meets-vintage-peace.jpg",     # Mon · 2nd Aliyah: 'Your threshing shall reach the grape harvest' & peace in the land
        "/art/bechukotai-land-sabbath-rest-teshuvah.jpg",        # Tue · 3rd Aliyah: Turning from Keri (chance) to humble Teshuvah & the Land's Sabbatical rest
        "/art/bechukotai-remembering-covenant-exile-hope.jpg",   # Wed · 4th Aliyah: Remembering the eternal Covenant with Jacob, Isaac & Abraham & never forsaken in exile (Lev 26:42-45)
        "/art/bechukotai-hekdesh-dedicating-home-field-sanctuary.jpg", # Thu · 5th Aliyah: Dedicating homes & fields to the Sanctuary (Hekdesh · Lev 27:5-16)
        "/art/bechukotai-erchin-sacred-value-every-soul.jpg",    # Fri · 6th Aliyah: Erchin — Intrinsic sacred value of every single human being (Lev 27)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Chazak, Chazak, VeNitchazek! — Completing Sefer Vayikra
    ),
    "bamidbar": (
        "/art/bamidbar-twelve-tribal-banners-encampment.jpg",    # Sun · 1st Aliyah: Ish Al Diglo — Twelve tribal banners around the Mishkan
        "/art/ki-tisa-half-shekel-equal-unity.jpg",              # Mon · 2nd Aliyah: Se'u Et Rosh — Counting every soul with love & dignity
        "/art/yitro-encampment-mount-sinai.jpg",                 # Tue · 3rd Aliyah: Four quadrants arrayed in harmony facing the Sanctuary
        "/art/pekudei-mishkan-accounting-moses-blessing.jpg",    # Wed · 4th Aliyah: Levite families safeguarding & carrying the sacred vessels
        "/art/bamidbar-tribe-of-levi-guardians-mishkan.jpg",     # Thu · 5th Aliyah: Tribe of Levi — Gershon, Kehat & Merari serving Aaron & counted from one month old (Num 3)
        "/art/ruth-harvest.jpg",                                 # Fri · 6th Aliyah: Preparing for Shavuot & Megillat Ruth's fields of kindness
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Carrying Holiness Wherever We Journey · Shabbat Bamidbar
    ),
    "nasso": (
        "/art/naso-birkat-kohanim-priestly-blessing.jpg",        # Sun · 1st Aliyah: Birkat Kohanim — Threefold Priestly Blessing of Peace (Shalom)
        "/art/terumah-golden-ark-shulchan.jpg",                  # Mon · 2nd Aliyah: Gershon & Merari carrying the Mishkan curtains & beams
        "/art/shabbat-lights-peace.jpg",                         # Tue · 3rd Aliyah: Shalom Bayit — Peace in the Jewish home above all
        "/art/canaan-olive-groves.jpg",                          # Wed · 4th Aliyah: The Nazirite vow & sacred balance in daily life
        "/art/terumah-willing-heart-gifts.jpg",                  # Thu · 5th Aliyah: Twelve Tribal Princes presenting identical dedication offerings
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",    # Fri · 6th Aliyah: Gentle Voice speaking from above the Ark (Num 7:89)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 'May the Lord Grant You Peace' · Shabbat Parashat Nasso
    ),
    "naso": (
        "/art/naso-birkat-kohanim-priestly-blessing.jpg",
        "/art/terumah-golden-ark-shulchan.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/terumah-willing-heart-gifts.jpg",
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "beha'alotcha": (
        "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg",  # Sun · 1st Aliyah: Aaron kindling the 7-branch Menorah & Two Pure-Silver Trumpets
        "/art/terumah-seven-branch-menorah.jpg",                 # Mon · 2nd Aliyah: Hammered from one solid block of pure gold (Mikshah Achat)
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",         # Tue · 3rd Aliyah: Pesach Sheni ('Why should we be left out?' — Second chances!)
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",    # Wed · 4th Aliyah: Pillar of Cloud & Fire guiding every journey of Israel
        "/art/yitro-matan-torah-sinai-shofar.jpg",               # Thu · 5th Aliyah (Erev Shavuot 5787): Standing anew at Mount Sinai
        "/art/shavuot-bikkurim-basket.jpg",                      # Fri · 6th Aliyah (SHAVUOT 5787 · 6 Sivan): First Fruits (Bikkurim) & Matan Torah
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah (2nd Day Shavuot): Seventy Elders, Humility of Moses & Shabbat
    ),
    "behaalotecha": (
        "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg",
        "/art/terumah-seven-branch-menorah.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",
        "/art/yitro-matan-torah-sinai-shofar.jpg",
        "/art/shavuot-bikkurim-basket.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "sh'lach": (
        "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",   # Sun · 1st Aliyah: Giant grapes of Eshkol, Caleb & Joshua's faith & Tekhelet Tzitzit
        "/art/hebron-oaks-mamre.jpg",                            # Mon · 2nd Aliyah: Caleb ascending alone to Hebron to pray at the Patriarchs' Cave
        "/art/promised-land.jpg",                                # Tue · 3rd Aliyah: 'Tovah Ha'Aretz Me'od Me'od!' — Eyes of faith over fear
        "/art/canaan-olive-groves.jpg",                          # Wed · 4th Aliyah: Land flowing with milk, honey, pomegranates & figs
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",         # Thu · 5th Aliyah: Mitzvah of Challah — Sanctifying the first portion of dough (Num 15:17)
        "/art/shabbat-lights-peace.jpg",                         # Fri · 6th Aliyah: Honoring the eternal Covenant of Shabbat (Num 15:32–36)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Mitzvat Tzitzit — Remembering all mitzvot · Shabbat Parashat Sh'lach
    ),
    "shelach": (
        "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/promised-land.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "shlach": (
        "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/promised-land.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "korach": (
        "/art/korach-aarons-blossoming-almond-staff.jpg",        # Sun · 1st Aliyah: Aaron's blossoming almond staff — humble spiritual leadership
        "/art/tetzaveh-golden-incense-altar-ketoret.jpg",        # Mon · 2nd Aliyah: Aaron standing between living and dead with Ketoret incense
        "/art/shemini-aaron-moses-blessing-israel.jpg",          # Tue · 3rd Aliyah: 'Loving peace and pursuing peace' — Aaron's gentle calling
        "/art/pekudei-mishkan-accounting-moses-blessing.jpg",    # Wed · 4th Aliyah: Moses's transparent integrity ('Not a single donkey have I taken')
        "/art/mishkan-tabernacle.jpg",                           # Thu · 5th Aliyah: Guardians of the Sanctuary — Kohanim & Levites serving in harmony
        "/art/vayikra-humble-minchah-flour-offering.jpg",        # Fri · 6th Aliyah: 'Covenant of Salt' & sustaining Israel's teachers (Num 18:19)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Respectful dialogue 'for the sake of Heaven' · Shabbat Korach
    ),
    "chukat": (
        "/art/chukat-song-of-the-well-miriam-spring.jpg",        # Sun · 1st Aliyah: 'Ali Be'er!' — Song of the Well & Miriam's miraculous desert spring
        "/art/ki-tisa-copper-laver-mirrors.jpg",                 # Mon · 2nd Aliyah: Parah Adumah & Mayim Chayim — Living waters of spiritual renewal
        "/art/beshalach-water-from-rock-horeb.jpg",              # Tue · 3rd Aliyah: Mei Merivah — Speaking gently & sanctifying G-d's Name (Num 20)
        "/art/chukat-aaron-mount-hor-eleazar-peace.jpg",         # Wed · 4th Aliyah: Mount Hor — Passing the priestly mantle in peace from Aaron to Elazar
        "/art/jordan-valley-dawn.jpg",                           # Thu · 5th Aliyah: Journeying peacefully around Edom toward the valleys of Arnon
        "/art/chukat-zot-hatorah-tent-of-wisdom-arnon.jpg",      # Fri · 6th Aliyah: 'Zot HaTorah' — Tent of wisdom, Valleys of Arnon & Leaders' Well (Num 21:14-20)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Gratitude for Everyday Living Water · Shabbat Parashat Chukat
    ),
    "chukas": (
        "/art/chukat-song-of-the-well-miriam-spring.jpg",
        "/art/ki-tisa-copper-laver-mirrors.jpg",
        "/art/beshalach-water-from-rock-horeb.jpg",
        "/art/chukat-aaron-mount-hor-eleazar-peace.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/chukat-zot-hatorah-tent-of-wisdom-arnon.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "balak": (
        "/art/balak-mah-tovu-tents-of-jacob.jpg",                # Sun · 1st Aliyah: 'Mah Tovu Ohalecha Yaakov!' — Privacy, modesty & tents of blessing
        "/art/bamidbar-twelve-tribal-banners-encampment.jpg",    # Mon · 2nd Aliyah: Israel encamped in dignified unity beneath its tribal banners
        "/art/balak-narrow-vineyard-path-humble-speech.jpg",     # Tue · 3rd Aliyah: Narrow vineyard lane, Tza'ar Ba'alei Chaim & humbled speech (Num 22:32-23:5)
        "/art/jordan-valley-dawn.jpg",                           # Wed · 4th Aliyah: Overlooking the lush Jordan Valley toward the Promised Land
        "/art/shabbat-lights-peace.jpg",                         # Thu · 5th Aliyah: Shalom Bayit — Sanctifying every home with warmth & respect
        "/art/balak-gardens-riverside-cedars-star-jacob.jpg",    # Fri · 6th Aliyah: Gardens beside a river, cedars beside water & Star of Jacob (Num 24:6-17)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Eternal Blessing Over Israel · Shabbat Parashat Balak
    ),
    "pinchas": (
        "/art/pinchas-daughters-zelophehad-justice.jpg",         # Sun · 1st Aliyah: Five wise daughters of Zelophehad advocating for Eretz Yisrael
        "/art/elijah-horeb.jpg",                                 # Mon · 2nd Aliyah: Covenant of Peace (Brit Shalom) & Elijah's still small voice
        "/art/bamidbar-twelve-tribal-banners-encampment.jpg",    # Tue · 3rd Aliyah: Second census of the new generation preparing to enter the Land
        "/art/yitro-counsel-judges-tents.jpg",                   # Wed · 4th Aliyah: Passing the torch to Joshua (Semichah — lighting candle from candle!)
        "/art/emor-sacred-festivals-omer-counting.jpg",          # Thu · 5th Aliyah: Complete cycle of Shabbat, Rosh Chodesh & Sacred Festivals (Num 28–29)
        "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg",  # Fri · 6th Aliyah: Daily Tamid light & rejoicing together on the Festivals
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 'My Covenant of Peace' (Brit Shalom) · Shabbat Parashat Pinchas
    ),
    "matot": (
        "/art/matot-sacred-word-keeping-promises.jpg",           # Sun · 1st Aliyah: Lo Yachel Devaro (Keeping One's Word) & Mutual Responsibility (Arvut)
        "/art/metzora-guarding-speech-clean-words.jpg",          # Mon · 2nd Aliyah: Sanctity of vows & guarding every word we speak (Num 30)
        "/art/shemini-kosher-table-holiness-daily-life.jpg",     # Tue · 3rd Aliyah: Hagalat Keilim — Koshering vessels & elevating physical tools (Num 31:23)
        "/art/jordan-valley-dawn.jpg",                           # Wed · 4th Aliyah: Green pastures of Gilead along the shimmering Jordan River
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg", # Thu · 5th Aliyah: 'VeHeyitem Nekiyim' — Transparent integrity before G-d & neighbors
        "/art/promised-land.jpg",                                # Fri · 6th Aliyah: Putting children & community ahead of possessions (Num 32:24)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Integrity of Speech & Brotherhood · Shabbat Parashat Matot
    ),
    "masei": (
        "/art/masei-forty-two-journeys-cities-of-refuge.jpg",    # Sun · 1st Aliyah: Eleh Masei — Forty-two journeys & welcoming road to City of Refuge
        "/art/masei-father-child-remembering-wilderness-stations.jpg", # Mon · 2nd Aliyah: Remembering every one of the 42 wilderness stages with gratitude (Num 33)
        "/art/canaan-olive-groves.jpg",                          # Tue · 3rd Aliyah: Sacred borders & fruitful heritage of Eretz Yisrael (Num 34)
        "/art/pinchas-daughters-zelophehad-justice.jpg",         # Wed · 4th Aliyah: Daughters of Zelophehad sealing tribal harmony & inheritance (Num 36)
        "/art/jordan-valley-dawn.jpg",                           # Thu · 5th Aliyah: Encamped beside the Jordan across from Jericho at the threshold of home
        "/art/masei-levite-teaching-cities-open-gates-refuge.jpg", # Fri · 6th Aliyah: 48 Levite teaching cities, greenbelts & welcoming Cities of Refuge (Num 35)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Chazak, Chazak, VeNitchazek! — Completing Sefer Bamidbar!
    ),
    "matot-masei": (
        "/art/matot-sacred-word-keeping-promises.jpg",
        "/art/masei-forty-two-journeys-cities-of-refuge.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/jordan-valley-dawn.jpg",
        "/art/pinchas-daughters-zelophehad-justice.jpg",
        "/art/promised-land.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "devarim": (
        "/art/devarim-moses-farewell-teaching-jordan.jpg",        # Sun · 1st Aliyah: Eleh HaDevarim — Moses's loving farewell discourse by the Jordan
        "/art/yitro-counsel-judges-tents.jpg",                   # Mon · 2nd Aliyah: Impartial courts — 'Listen equally to small and great' (Deut 1:17)
        "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",   # Tue · 3rd Aliyah: Remembering the spies & choosing courage over fear (Deut 1:25)
        "/art/devarim-carried-like-father-child-seir-provision.jpg", # Wed · 4th Aliyah: Carried 'as a father carries his child', honest trade passing Seir & 'you lacked nothing' (Deut 1:31, 2:1-7)
        "/art/jordan-valley-dawn.jpg",                           # Thu · 5th Aliyah: Standing at the Jordan threshold overlooking Eretz Yisrael
        "/art/devarim-shabbat-chazon-vision-rebuilding-love.jpg", # Fri · 6th Aliyah (Erev Shabbat Chazon): Yearning for Jerusalem & rebuilding in love & Tzedakah (Isa 1:27)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah (Shabbat Chazon): Vision of the Rebuilt Sanctuary & Peace
    ),
    "vaetchanan": (
        "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg",   # Sun · 1st Aliyah: Shema Yisrael, Tefillin, Slanted Mezuzah & Teaching Our Children
        "/art/devarim-moses-farewell-teaching-jordan.jpg",       # Mon · 2nd Aliyah: Vaetchanan — Moses's heartfelt prayer & love for Eretz Yisrael
        "/art/yitro-matan-torah-sinai-shofar.jpg",               # Tue · 3rd Aliyah: Standing anew at Mount Sinai — Revelation & National Memory
        "/art/sinai-tablets.jpg",                                # Wed · 4th Aliyah: Aseret HaDibrot — Ten Commandments & 'Guard the Shabbat' (Shamor)
        "/art/vaetchanan-nachamu-comfort-neighbor-peace.jpg",    # Thu · 5th Aliyah: Honoring every neighbor's blessing (Deut 5:17-18) & Shabbat Nachamu consolation (Isa 40:1)
        "/art/vayikra-children-learning-torat-kohanim.jpg",      # Fri · 6th Aliyah: 'VeShinantam LeVanecha' — Passing Torah across every generation
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah (SHABBAT NACHAMU): 'Comfort, Comfort My People!' · Shabbat Peace
    ),
    "eikev": (
        "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg", # Sun · 1st Aliyah: Seven Species of Eretz Yisrael & Birkat HaMazon (Grace After Meals)
        "/art/beshalach-manna-wilderness-dawn.jpg",              # Mon · 2nd Aliyah: 'Not by bread alone does humanity live' (Deut 8:3)
        "/art/ki-tisa-second-tablets-thirteen-attributes.jpg",   # Tue · 3rd Aliyah: Carving the Second Tablets & Covenant of Forgiveness (Deut 10)
        "/art/canaan-olive-groves.jpg",                          # Wed · 4th Aliyah (TU B'AV 5787 · 15 Av): Day of Joy, Unity & Vineyards of Judea
        "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg",   # Thu · 5th Aliyah: Second Paragraph of Shema (Vehayah Im Shamoa · Deut 11:13–21)
        "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg", # Fri · 6th Aliyah: Seasonal rain & 'A Land G-d's Eyes Rest Upon Always' (Deut 11:12)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 'And You Shall Eat, Be Satisfied, and Bless' · Shabbat Eikev
    ),
    "ekev": (
        "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg",
        "/art/beshalach-manna-wilderness-dawn.jpg",
        "/art/ki-tisa-second-tablets-thirteen-attributes.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg",
        "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "re'eh": (
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",           # Sun · 1st Aliyah: Patoach Tiftach — Dignified Tzedakah & Joyful Festival Hospitality
        "/art/solomon-temple.jpg",                               # Mon · 2nd Aliyah: The Chosen Place in Jerusalem — Unity of Sanctuary (Deut 12)
        "/art/shemini-kosher-table-holiness-daily-life.jpg",     # Tue · 3rd Aliyah: Kashrut & Sanctifying Every Daily Meal (Deut 14)
        "/art/behar-shemittah-yovel-shofar-liberty.jpg",         # Wed · 4th Aliyah: Shemittah Debt Release & Generous Lending Before the 7th Year (Deut 15)
        "/art/emor-sacred-festivals-omer-counting.jpg",          # Thu · 5th Aliyah: Three Pilgrimage Festivals — Pesach, Shavuot & Sukkot (Deut 16)
        "/art/canaan-olive-groves.jpg",                          # Fri · 6th Aliyah: 'See! I Place Before You Today Blessing' (Deut 11:26)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 'You Shall Rejoice on Your Festival' · Shabbat Parashat Re'eh
    ),
    "reeh": (
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",
        "/art/solomon-temple.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/behar-shemittah-yovel-shofar-liberty.jpg",
        "/art/emor-sacred-festivals-omer-counting.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "shoftim": (
        "/art/shoftim-tzedek-tzedek-tirdof-city-gates.jpg",      # Sun · 1st Aliyah: Tzedek, Tzedek Tirdof — Impartial Courts at Every City Gate (Deut 16:18)
        "/art/yitro-counsel-judges-tents.jpg",                   # Mon · 2nd Aliyah: Honest, humble judges & rejecting all bribery (Deut 16:19)
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg", # Tue · 3rd Aliyah: Equal standing for rich & poor and ethical leadership
        "/art/torah-scribe-sofer.jpg",                           # Wed · 4th Aliyah: The King's Personal Torah Scroll — Humility in Power (Deut 17:18–20)
        "/art/masei-forty-two-journeys-cities-of-refuge.jpg",    # Thu · 5th Aliyah: Expanding Cities of Refuge & Smooth Welcoming Roads (Deut 19)
        "/art/canaan-olive-groves.jpg",                          # Fri · 6th Aliyah: Bal Tashchit — Protecting Fruit Trees & Stewardship of Nature (Deut 20:19)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 'Justice, Justice Shall You Pursue!' · Shabbat Parashat Shoftim
    ),
    "ki-teitzei": (
        "/art/ki-teitzei-hashavat-aveidah-returning-lost-sheep.jpg", # Sun · 1st Aliyah: Hashavat Aveidah (Returning Lost Lamb), Shiluach HaKen & Ma'akeh
        "/art/mishpatim-helping-burdened-donkey.jpg",            # Mon · 2nd Aliyah: Helping lift a neighbor's fallen animal together (Deut 22:4)
        "/art/mishpatim-compassion-cloak-sunset.jpg",            # Tue · 3rd Aliyah: Paying workers on time & returning a cloak before sunset (Deut 24:12–15)
        "/art/kedoshim-peah-corner-harvest-chesed.jpg",          # Wed · 4th Aliyah: Shikchah — Leaving forgotten sheaves & olive boughs for the poor (Deut 24:19)
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg", # Thu · 5th Aliyah: Honest weights & measures — Even Shleimah VeTzedek (Deut 25:15)
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",         # Fri · 6th Aliyah: Protecting the stranger, orphan & widow with dignity
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 74 Mitzvot of Everyday Kindness · Shabbat Parashat Ki Teitzei
    ),
    "ki-tetzei": (
        "/art/ki-teitzei-hashavat-aveidah-returning-lost-sheep.jpg",
        "/art/mishpatim-helping-burdened-donkey.jpg",
        "/art/mishpatim-compassion-cloak-sunset.jpg",
        "/art/kedoshim-peah-corner-harvest-chesed.jpg",
        "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg",
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "ki-tavo": (
        "/art/ki-tavo-bikkurim-joyful-procession-jerusalem.jpg",   # Sun · 1st Aliyah: Mitzvat Bikkurim — Joyful First-Fruits Procession to Jerusalem
        "/art/shavuot-bikkurim-basket.jpg",                      # Mon · 2nd Aliyah: Woven Basket of Seven Species & Mikra Bikkurim gratitude (Deut 26:5)
        "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg", # Tue · 3rd Aliyah: 'VeSamachta BeChol HaTov' — Rejoicing in all the good G-d gives
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",         # Wed · 4th Aliyah: Vidui Ma'aser — Sharing tithes with Levite, stranger, orphan & widow
        "/art/shechem-valley-gates.jpg",                         # Thu · 5th Aliyah: Mount Gerizim & Mount Ebal — Covenant of Mutual Blessing (Deut 27)
        "/art/torah-scribe-sofer.jpg",                           # Fri · 6th Aliyah: Inscribing the Torah clearly in 70 languages upon stones (Deut 27:8)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 'Walk in His Ways' — Preparing the Heart in Elul · Shabbat Ki Tavo
    ),
    "nitzavim": (
        "/art/nitzavim-all-israel-standing-together-choose-life.jpg", # Sun · 1st Aliyah: Atem Nitzavim Hayom Kulchem — All ranks standing united & Choose Life!
        "/art/devarim-moses-farewell-teaching-jordan.jpg",       # Mon · 2nd Aliyah: Covenant uniting present & all future generations (Deut 29:14)
        "/art/nitzavim-lo-bashamayim-torah-close-heart.jpg",     # Tue · 3rd Aliyah: 'Lo BaShamayim Hi' — Torah is not in heaven; very close to you! (Deut 30:11-14)
        "/art/nitzavim-ingathering-ends-of-heaven-teshuvah.jpg", # Wed · 4th Aliyah: Eternal promise of Teshuvah & ingathering from the ends of heaven (Deut 30:1-5)
        "/art/nitzavim-selichot-elul-dawn-open-heart.jpg",       # Thu · 5th Aliyah: Selichot Dawn — Opening our hearts in Teshuvah during Elul (Deut 30:6-10)
        "/art/rosh-hashanah-shofar.jpg",                         # Fri · 6th Aliyah: Elul Shofar — Awakening the soul right before Rosh Hashanah
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: 'Therefore Choose Life!' · Shabbat Parashat Nitzavim
    ),
    "vayeilech": (
        "/art/vayeilech-hakhel-writing-torah-scroll-generation.jpg", # Sun · 1st Aliyah: Mitzvat Hakhel & 613th Mitzvah — Writing a Sefer Torah across generations
        "/art/devarim-moses-farewell-teaching-jordan.jpg",       # Mon · 2nd Aliyah: 'Vayeilech Moshe' — Walking forward in growth at 120 (Deut 31:1)
        "/art/yitro-counsel-judges-tents.jpg",                   # Tue · 3rd Aliyah: 'Chazak VeEmatz' — Moses empowering Joshua with courage (Deut 31:7)
        "/art/torah-scribe-sofer.jpg",                           # Wed · 4th Aliyah: Every Jew's share in authoring a living Torah scroll (Deut 31:19)
        "/art/nitzavim-selichot-elul-dawn-open-heart.jpg",       # Thu · 5th Aliyah: Selichot & Final Days of Elul — 'The King Is in the Field' & forgiveness
        "/art/shabbat-lights-peace.jpg",                         # Fri · 6th Aliyah (EREV ROSH HASHANAH 5788 · 29 Elul): Welcoming the New Year in peace
        "/art/rosh-hashanah-shofar.jpg",                         # Sat · 7th Aliyah (1ST DAY ROSH HASHANAH 5788 · 1 Tishrei): Shanah Tovah U'Metukah!
    ),
    "nitzavim-vayeilech": (
        "/art/nitzavim-all-israel-standing-together-choose-life.jpg",
        "/art/vayeilech-hakhel-writing-torah-scroll-generation.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/torah-scribe-sofer.jpg",
        "/art/nitzavim-selichot-elul-dawn-open-heart.jpg",
        "/art/rosh-hashanah-shofar.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "ha'azinu": (
        "/art/haazinu-song-of-heaven-earth-rain-dew.jpg",        # Sun · 1st Aliyah (2nd Day Rosh Hashanah): Song of Heaven & Earth, Dew & Eagle's Wings
        "/art/rosh-hashanah-shofar.jpg",                         # Mon · 2nd Aliyah: Ten Days of Teshuvah — Awakening the Heart With the Shofar
        "/art/devarim-moses-farewell-teaching-jordan.jpg",       # Tue · 3rd Aliyah: 'Remember the Days of Old; Ask Your Elders' (Deut 32:7)
        "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg", # Wed · 4th Aliyah: Aseret Yemei Teshuvah — Reconciliation & Returning With Whole Heart
        "/art/jonah-sea.jpg",                                    # Thu · 5th Aliyah: Book of Jonah & Universal Compassion Entering Yom Kippur
        "/art/yom-kippur-white-ark.jpg",                         # Fri · 6th Aliyah: Preparing Pure Hearts for Shabbat Shuvah & Yom Kippur
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah (SHABBAT SHUVAH): 'Return, O Israel!' · Peace & Renewal
    ),
    "ha-azinu": (
        "/art/haazinu-song-of-heaven-earth-rain-dew.jpg",
        "/art/rosh-hashanah-shofar.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg",
        "/art/jonah-sea.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "haazinu": (
        "/art/haazinu-song-of-heaven-earth-rain-dew.jpg",
        "/art/rosh-hashanah-shofar.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg",
        "/art/jonah-sea.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "v'zot-haberachah": (
        "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg",# Sun · 1st Aliyah: Simchat Torah Hakafot — Dancing With Torah & Beginning Genesis Anew!
        "/art/yom-kippur-white-ark.jpg",                         # Mon · 2nd Aliyah (YOM KIPPUR 5788 · 10 Tishrei): White Parochet & Pure Renewal
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",    # Tue · 3rd Aliyah: Walking Forward Forgiven & Renewed Into Joy
        "/art/devarim-moses-farewell-teaching-jordan.jpg",       # Wed · 4th Aliyah: Moses Blessing Every Single Tribe Before Mount Nebo (Deut 33)
        "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg",  # Thu · 5th Aliyah: Finishing Deuteronomy & Immediately Rolling Back to Bereshit!
        "/art/shabbat-lights-peace.jpg",                         # Fri · 6th Aliyah (EREV SUKKOT 5788 · 14 Tishrei): Welcoming the Festival of Joy
        "/art/sukkot-arba-minim.jpg",                            # Sat · 7th Aliyah (1ST DAY SUKKOT 5788 · 15 Tishrei): Golden Etrog, Lulav & Sukkah!
    ),
    "v-zot-haberachah": (
        "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/sukkot-arba-minim.jpg",
    ),
    "vezot-haberachah": (
        "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg",
        "/art/yom-kippur-white-ark.jpg",
        "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg",
        "/art/devarim-moses-farewell-teaching-jordan.jpg",
        "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/sukkot-arba-minim.jpg",
    ),
    "chayei-sara": (
        "/art/chayei-sara-rebecca-kindness-well-camels.jpg",     # Sun · 1st Aliyah: Rebecca's Unprompted Kindness (Chesed) Drawing Water for 10 Camels
        "/art/hebron-oaks-mamre.jpg",                            # Mon · 2nd Aliyah: Sarah's 127 Radiant Years & the Hills of Hebron (Gen 23:1)
        "/art/hebron-machpelah-procession.jpg",                  # Tue · 3rd Aliyah: Abraham Acquiring the Cave of Machpelah as Eternal Heritage (Gen 23)
        "/art/chayei-sara-eliezer-faithful-mission-hospitality-haran.jpg", # Wed · 4th Aliyah: Eliezer's Faithful Integrity & Hospitality in Aram Naharaim (Gen 24:26-40)
        "/art/rachel-well-haran.jpg",                            # Thu · 5th Aliyah: Evening at the Well & Hospitality in Aram Naharaim
        "/art/shabbat-lights-peace.jpg",                         # Fri · 6th Aliyah: Sarah's Shabbat Candles Relit in Rebecca's Tent (Gen 24:67)
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Continuity of Kindness Across Generations · Shabbat Chayei Sara
    ),
    "chayei-sarah": (
        "/art/chayei-sara-rebecca-kindness-well-camels.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/hebron-machpelah-procession.jpg",
        "/art/chayei-sara-eliezer-faithful-mission-hospitality-haran.jpg",
        "/art/rachel-well-haran.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "toldot": (
        "/art/toldot-isaac-wells-of-peace-rechovot.jpg",         # Sun · 1st Aliyah: Isaac Reopening Abraham's Wells & Naming Rechovot (Peace!)
        "/art/samson-wheat-fields.jpg",                          # Mon · 2nd Aliyah: Isaac's Hundredfold Harvest of Blessing in the Land (Gen 26:12)
        "/art/negev-desert-pillars.jpg",                         # Tue · 3rd Aliyah: Steadfast Faith in Beersheba & the Negev (Gen 26:23)
        "/art/canaan-olive-groves.jpg",                          # Wed · 4th Aliyah: Fragrance of the Blessed Field — Rei'ach Sadeh (Gen 27:27)
        "/art/abraham-stars.jpg",                                # Thu · 5th Aliyah: Passing the Covenant Blessing of Abraham to Jacob (Gen 28:4)
        "/art/jerusalem-scroll.jpg",                             # Fri · 6th Aliyah: 'HaKol Kol Yaakov' — The Voice of Study, Prayer & Kindness
        "/art/shabbat-table-candles.jpg",                        # Sat · 7th Aliyah: Wells of Peace & Ancestral Heritage · Shabbat Parashat Toldot
    ),
    "beha-alotcha": (
        "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg",
        "/art/terumah-seven-branch-menorah.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/pekudei-cloud-of-glory-mishkan-completion.jpg",
        "/art/yitro-matan-torah-sinai-shofar.jpg",
        "/art/shavuot-bikkurim-basket.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "sh-lach": (
        "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg",
        "/art/hebron-oaks-mamre.jpg",
        "/art/promised-land.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/tzav-todah-thanksgiving-forty-loaves.jpg",
        "/art/shabbat-lights-peace.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
    "re-eh": (
        "/art/reeh-open-hand-tzedakah-festival-joy.jpg",
        "/art/solomon-temple.jpg",
        "/art/shemini-kosher-table-holiness-daily-life.jpg",
        "/art/behar-shemittah-yovel-shofar-liberty.jpg",
        "/art/emor-sacred-festivals-omer-counting.jpg",
        "/art/canaan-olive-groves.jpg",
        "/art/shabbat-table-candles.jpg",
    ),
}


def select_slide_illustration(slide: dict, parasha_key: str = "", fallback_art: str = "/art/jerusalem-scroll.jpg", used_arts: set | None = None) -> tuple[str, str]:
    """Match a slide to its most accurate UNUSED museum painting — strictly respecting story boundaries so unrelated scenes (like Esau & Jacob hugging) never leak into other Parashiyot."""
    used = used_arts if used_arts is not None else set()
    p_slug = (parasha_key or "").lower().strip().replace(" ", "-")
    # Match against the actual Torah verse/title/kicker — NOT incidental Talmud tractate citations (like 'Shabbat 22a') in commentary!
    blob = " ".join(
        str(slide.get(k) or "") for k in ("title", "ref", "kicker", "en_text")
    ).lower()

    # Granular, story-accurate scene rules (specific Vayeshev/Miketz/Vayigash/Vayechi moments first!)
    keyword_rules = [
        # Completing 54/54 Parashiyot — Ha'Azinu, V'Zot HaBerachah (Simchat Torah), Chayei Sara (Rebecca at the Well), Toldot (Isaac's Wells of Peace)
        (("vindicate his people", "compassion on his servants", "shabbat shuvah", "ten days of teshuvah", "aseret yemei teshuvah", "reconcile"), "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg"),
        (("give ear, o heavens", "drop as the rain", "distill as the dew", "eagle that stirs", "ha'azinu", "haazinu", "remember the days of old"), "/art/haazinu-song-of-heaven-earth-rain-dew.jpg"),
        (("chatan torah", "chatan bereshit", "kol hanearim", "mighty hand", "great awesome power", "eyes of all israel"), "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg"),
        (("found favor", "found grace", "noah found grace", "provide us relief", "comfort us from our work", "shem, ham, and japheth"), "/art/bereshit-noah-found-grace-shabbat-blessing.jpg"),
        (("covenant with you and with your offspring", "everlasting covenant", "be fertile and increase", "noahide", "every living creature", "ararat", "olive leaf", "man of the soil"), "/art/noach-seven-noahide-laws-stewardship-ararat.jpg"),
        (("valley in the land of shinar", "plain of shinar", "tower with its top", "babel", "one language", "confound their speech", "descendants of shem", "eber", "seventy nations", "scattered them over the face"), "/art/noach-shem-ever-seventy-nations-shinar.jpg"),
        (("go forth from your native land", "go forth from your land", "lech lecha", "you shall be a blessing", "persons that they had acquired in haran", "souls they had made in haran", "terebinth of moreh", "terebinths of moreh"), "/art/lech-lecha-journey-from-haran-souls-canaan.jpg"),
        (("beer-lahai-roi", "beer lachai roi", "father of a multitude of nations", "your name shall be abraham", "walk in my ways and be blameless", "everlasting covenant", "hagar", "ninety-nine years old"), "/art/lech-lecha-covenant-new-names-beer-lachai-roi.jpg"),
        (("judge of all the earth", "dust and ashes", "fifty innocent", "ten innocent", "sake of the ten", "baked unleavened bread", "lot was sitting in the gate"), "/art/vayera-abraham-plea-mercy-justice-hebron.jpg"),
        (("seven ewes", "beer-sheba", "beersheba", "planted a tamarisk", "eshel", "abimelech", "everlasting god", "swore an oath", "well of water"), "/art/vayera-beer-sheva-covenant-peace-eshel-inn.jpg"),
        (("garden in eden", "river issued from eden", "to till it and tend it", "to work it and keep it", "four branches", "pishon", "gihon", "tree of life"), "/art/bereshit-garden-of-eden-four-rivers-stewardship.jpg"),
        (("this is the blessing", "v'zot haberachah", "vezot haberachah", "simchat torah", "hakafot", "torah that moses commanded"), "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg"),
        (("not eat until i have told", "will not eat until", "spoken my words", "unloaded the camels", "straw and feed", "led me on the right way", "blessed be the lord, the god of my master"), "/art/chayei-sara-eliezer-faithful-mission-hospitality-haran.jpg"),
        (("draw for your camels", "ten camels", "rebecca", "rivkah", "pitcher", "trough", "chayei sara", "chayei sarah", "eliezer"), "/art/chayei-sara-rebecca-kindness-well-camels.jpg"),
        (("dug again the wells", "rehoboth", "rechovot", "made room for us", "hundredfold", "toldot", "isaac sowed"), "/art/toldot-isaac-wells-of-peace-rechovot.jpg"),
        # Parashat Ki Tavo, Nitzavim & Vayeilech — Bikkurim Procession, Standing United & Choose Life, Hakhel & Writing Torah
        (("first of all the fruit", "bikkurim", "put it in a basket", "rejoice in all the good", "ki tavo", "gerizim", "wandering aramean"), "/art/ki-tavo-bikkurim-joyful-procession-jerusalem.jpg"),
        (("open your heart", "circumcise your heart", "love the lord your god with all your heart", "selichot", "king is in the field", "rejoice over you for good"), "/art/nitzavim-selichot-elul-dawn-open-heart.jpg"),
        (("ends of heaven", "gather you from all", "restore your fortunes", "return to the lord", "uprooted them", "bring you to the land that your ancestors"), "/art/nitzavim-ingathering-ends-of-heaven-teshuvah.jpg"),
        (("not in heaven", "lo bashamayim", "across the sea", "very close to you", "in your mouth and in your heart"), "/art/nitzavim-lo-bashamayim-torah-close-heart.jpg"),
        (("stand this day all of you", "atem nitzavim", "woodchopper", "water-drawer", "choose life", "nitzavim"), "/art/nitzavim-all-israel-standing-together-choose-life.jpg"),
        (("assemble the people", "hakhel", "write for yourselves this song", "vayeilech", "hundred and twenty years", "be strong and of good courage", "chazak ve'ematz"), "/art/vayeilech-hakhel-writing-torah-scroll-generation.jpg"),
        # Parashat Re'eh, Shoftim & Ki Teitzei — Open-Handed Tzedakah, Tzedek City Gates, Hashavat Aveidah & Ma'akeh
        (("open your hand", "patoach tiftach", "rejoice in your feast", "vesamachta", "blessing and a curse", "re'eh", "reeh", "poor will never cease"), "/art/reeh-open-hand-tzedakah-festival-joy.jpg"),
        (("judges and officers", "justice, justice", "tzedek, tzedek", "all your gates", "not take a bribe", "shoftim", "bal tashchit", "tree of the field"), "/art/shoftim-tzedek-tzedek-tirdof-city-gates.jpg"),
        (("lost", "hide yourself", "surely bring them back", "hashavat aveidah", "bird's nest", "shiluach haken", "parapet", "battlement", "ma'akeh", "ki teitzei", "ki tetzei"), "/art/ki-teitzei-hashavat-aveidah-returning-lost-sheep.jpg"),
        # Sefer Devarim Launch — Devarim (Moses's Farewell), Vaetchanan (Shema/Tefillin/Mezuzah), Eikev (Seven Species & Birkat HaMazon)
        (("shabbat chazon", "zion shall be redeemed", "vision of isaiah", "rebuilding jerusalem", "ahavat yisrael"), "/art/devarim-shabbat-chazon-vision-rebuilding-love.jpg"),
        (("father carries his son", "hill country of seir", "lacked nothing", "purchase food from them", "forty years the lord", "remained at kadesh"), "/art/devarim-carried-like-father-child-seir-provision.jpg"),
        (("these are the words", "eleh hadevarim", "small and great", "devarim", "beyond the jordan"), "/art/devarim-moses-farewell-teaching-jordan.jpg"),
        (("comfort ye", "nachamu", "not covet", "not crave your neighbor", "false witness against your neighbor"), "/art/vaetchanan-nachamu-comfort-neighbor-peace.jpg"),
        (("hear, o israel", "shema yisrael", "teach them diligently", "veshinantam", "sign upon your hand", "frontlets", "doorposts of your house", "mezuzah", "tefillin", "vaetchanan"), "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg"),
        (("land of wheat", "seven species", "shivat haminim", "eat and be satisfied", "birkat hamazon", "grace after meals", "not by bread alone", "eikev", "ekev"), "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg"),
        # Completing Sefer Bamidbar — Balak (Mah Tovu), Pinchas (Daughters of Zelophehad), Matot (Sacred Word & Arvut), Masei (42 Journeys & Cities of Refuge)
        (("palm-groves", "gardens beside a river", "cedars beside the water", "star rises from jacob", "star shall step forth", "darach kochav"), "/art/balak-gardens-riverside-cedars-star-jacob.jpg"),
        (("beaten your jenny", "shied away", "lane between the vineyards", "vineyard", "word that god puts in my mouth", "put a word in balaam"), "/art/balak-narrow-vineyard-path-humble-speech.jpg"),
        (("how goodly are your tents", "mah tovu", "your tents, o jacob", "cedar trees beside", "winding brooks", "balak", "balaam"), "/art/balak-mah-tovu-tents-of-jacob.jpg"),
        (("zelophehad", "tzelofchad", "speak rightly", "mahlah", "tirzah", "daughters of", "inheritance among", "covenant of peace", "brit shalom", "pinchas"), "/art/pinchas-daughters-zelophehad-justice.jpg"),
        (("break his word", "profane his word", "lo yachel", "vow unto", "reuben and the children of gad", "cities for your little ones", "folds for your sheep", "matot"), "/art/matot-sacred-word-keeping-promises.jpg"),
        (("forty-eight cities", "pasture land", "trial before the assembly", "serve as a refuge", "six cities of refuge", "manslayer"), "/art/masei-levite-teaching-cities-open-gates-refuge.jpg"),
        (("rimmon-perez", "libnah", "rissah", "makheloth", "ezion-geber", "set out from", "encamped at", "marches by their starting places"), "/art/masei-father-child-remembering-wilderness-stations.jpg"),
        (("these are the journeys", "eleh masei", "forty-two", "cities of refuge", "ir miklat", "levite cities", "borders of the land", "masei"), "/art/masei-forty-two-journeys-cities-of-refuge.jpg"),
        # Parashat Sh'lach, Korach & Chukat — Eshkol Grapes & Tzitzit, Aaron's Blossoming Almond Staff, Song of the Well (Be'er Miriam)
        (("cluster of grapes", "eshkol", "caleb", "spies", "grasshoppers", "exceedingly good", "fringes", "tzitzit", "thread of blue", "tekhelet", "sh'lach", "shelach"), "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg"),
        (("blossomed", "almond", "ripe almonds", "staff of aaron", "rod of aaron", "budded", "korach", "twelve rods", "twelve staffs"), "/art/korach-aarons-blossoming-almond-staff.jpg"),
        (("mount hor", "strip aaron", "put them on eleazar", "whole house of israel wept for aaron", "thirty days", "beaten track", "king's highway"), "/art/chukat-aaron-mount-hor-eleazar-peace.jpg"),
        (("tributary wadis", "valleys of arnon", "settled country of ar", "assemble the people that i may give them water", "nobles of the people delved", "zot hatorah"), "/art/chukat-zot-hatorah-tent-of-wisdom-arnon.jpg"),
        (("spring up, o well", "song of the well", "ali be'er", "be'er miriam", "well of miriam", "princes dug", "chukat", "red heifer", "parah adumah"), "/art/chukat-song-of-the-well-miriam-spring.jpg"),
        # Sefer Bamidbar — Twelve Tribal Banners, Birkat Kohanim, Aaron Kindling Menorah & Two Silver Trumpets
        (("advance the tribe of levi", "tribe of levi", "from one month old", "gershon", "kohath", "merari", "duties of the tent of meeting"), "/art/bamidbar-tribe-of-levi-guardians-mishkan.jpg"),
        (("by his standard", "ensigns", "tribal banners", "ish al diglo", "encamp around", "wilderness of sinai", "bamidbar"), "/art/bamidbar-twelve-tribal-banners-encampment.jpg"),
        (("bless you and keep you", "bless you and guard you", "make his face shine", "grant you peace", "birkat kohanim", "priestly blessing", "nasso", "naso"), "/art/naso-birkat-kohanim-priestly-blessing.jpg"),
        (("two silver trumpets", "trumpets of silver", "chatzotzrot", "when you set up the lamps", "light the lamps", "beha'alotcha", "behaalotecha", "rise up, o lord"), "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg"),
        # Parashat Emor, Behar & Bechukotai — Sacred Festivals & Omer, Shemittah & Jubilee Liberty, Gentle Rain & Peace
        (("appointed times", "mo'adei", "count seven", "sefirat haomer", "sheaf of the wave", "citron", "boughs of leafy", "emor"), "/art/emor-sacred-festivals-omer-counting.jpg"),
        (("proclaim liberty", "jubilee", "yovel", "fiftieth year", "sabbath for the land", "shemittah", "seventh year shall be a sabbath", "behar"), "/art/behar-shemittah-yovel-shofar-liberty.jpg"),
        (("what shall we eat in the seventh year", "command my blessing", "sixth year", "produce for three years", "dwell in the land in safety"), "/art/behar-sixth-year-triple-harvest-trust.jpg"),
        (("to me the people of israel are servants", "they are my servants", "go out in the year of jubilee", "kinsman", "redeemed", "avodai hem"), "/art/behar-avodai-hem-spiritual-liberty.jpg"),
        (("threshing shall reach", "vintage shall reach", "eat your bread to the full", "lie down and none shall make you afraid", "peace in the land"), "/art/bechukotai-threshing-meets-vintage-peace.jpg"),
        (("make up for its sabbath years", "rest its sabbaths", "remain hostile to me", "walk contrary unto me", "land shall be repaid its sabbaths"), "/art/bechukotai-land-sabbath-rest-teshuvah.jpg"),
        (("remember my covenant with jacob", "covenant with isaac", "covenant with abraham", "remember the land", "not reject them", "break my covenant with them", "yet even then"), "/art/bechukotai-remembering-covenant-exile-hope.jpg"),
        (("walk in my statutes", "rains in their season", "grant peace in the land", "none shall make you afraid", "bechukotai"), "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg"),
        (("consecrates his house", "sanctifies his house", "consecrates part of his ancestral", "field of his possession", "homer of barley seed", "hekdesh"), "/art/bechukotai-hekdesh-dedicating-home-field-sanctuary.jpg"),
        (("valuation", "vow of persons", "too poor to pay", "according to the ability", "erchin"), "/art/bechukotai-erchin-sacred-value-every-soul.jpg"),
        # Parashat Achrei Mot & Kedoshim — Yom Kippur White Linen, Pe'ah Harvest Chesed, VeAhavta & Honest Scales
        (("holy linen tunic", "white linen", "bigdei lavan", "day of atonement", "censer full of coals", "cloud of the incense", "achrei mot", "acharei mot"), "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg"),
        (("corner of your field", "gleanings", "pe'ah", "leket", "leave them for the poor", "poor and the stranger"), "/art/kedoshim-peah-corner-harvest-chesed.jpg"),
        (("love your neighbor", "veahavta", "rise before the aged", "hoary head", "honor the face of the old", "just balances", "just weights", "honest scales", "kedoshim"), "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg"),
        (("plant all manner of trees", "plant any tree for food", "fourth year all its fruit", "orlah", "neta revai", "fifth year you may eat"), "/art/kedoshim-planting-trees-generations-neta-revai.jpg"),
        # Parashat Shemini Kashrut, Tazria Covenant Welcome & Metzora Guarding Speech
        (("fins and scales", "snapir", "kaskeset", "sanctify yourselves", "be holy, for i am holy", "kashrut", "kosher", "clean and the unclean"), "/art/shemini-kosher-table-holiness-daily-life.jpg"),
        (("on the eighth day", "brit milah", "covenant of abraham", "newborn", "sandak", "tazria"), "/art/tazria-brit-milah-joyful-welcome.jpg"),
        (("garment of wool", "linen garment", "warp or the woof", "dwell alone", "outside the camp", "washed a second time"), "/art/tazria-garments-of-soul-renewal-linen.jpg"),
        (("brought to aaron the priest", "priest shall examine", "priest shall pronounce", "seven days", "pronounce him clean"), "/art/tazria-kohen-compassion-reflection.jpg"),
        (("cedar wood", "hyssop", "scarlet yarn", "living birds", "running water", "spring water", "shmirat halashon", "lashon hara", "metzora"), "/art/metzora-guarding-speech-clean-words.jpg"),
        (("come into the land of canaan", "stones of the house", "other stones", "fresh plaster", "empty the house"), "/art/metzora-hidden-treasures-land-israel.jpg"),
        # Parashat Shmini / Shemini — Eighth Day Priestly Blessing (Aaron & Moses Blessing Israel)
        (("eighth day", "lifted up his hands toward the people", "blessed the people", "glory of the lord appeared to all", "birkat kohanim", "shemini", "shmini"), "/art/shemini-aaron-moses-blessing-israel.jpg"),
        # Parashat Tzav & Purim — Perpetual Altar Fire (Esh Tamid), Thanksgiving 40 Loaves (Todah), Purim Four Mitzvot
        (("perpetual fire", "continual fire", "never go out", "esh tamid", "take up the ashes", "terumat hadeshen", "fire on the altar"), "/art/tzav-perpetual-fire-esh-tamid.jpg"),
        (("thanksgiving", "korban todah", "todah", "unleavened cakes", "leavened bread", "forty loaves", "eaten on the day"), "/art/tzav-todah-thanksgiving-forty-loaves.jpg"),
        (("purim", "megillah", "megillat esther", "mishloach manot", "matanot laevyonim", "hamantaschen", "mordechai", "shushan", "v'nahafoch"), "/art/purim-megillah-mishloach-manot-joy.jpg"),
        # Parashat Vayikra — Affectionate Call From Ohel Moed, Poor Person's Flour Minchah & Salt, Pure Children Learning
        (("called to moses", "called unto moses", "out of the tent of meeting", "small aleph", "vayikra"), "/art/vayikra-humble-call-ohel-moed.jpg"),
        (("meal offering", "grain offering", "fine flour", "minchah", "season with salt", "covenant of salt", "frankincense", "handful of fine"), "/art/vayikra-humble-minchah-flour-offering.jpg"),
        (("when a ruler sins", "ruler has sinned", "leader sins", "unwittingly", "ashrei", "chatat", "confess that in which"), "/art/vayikra-ashrei-humble-leader-accountability.jpg"),
        (("torat kohanim", "let the pure", "children", "sweeter than honey", "melamed"), "/art/vayikra-children-learning-torat-kohanim.jpg"),
        # Parashat Vayakhel & Pekudei — Wise-Hearted Weaving, Transparent Accounting & Blessing, Cloud of Glory Finale
        (("wise-hearted", "women who were wise", "spun with their hands", "bring much more than enough", "restrained from bringing", "oholiab", "vayakhel"), "/art/vayakhel-wise-hearted-artisans-weaving.jpg"),
        (("these are the accounts", "reckoning", "ithamar", "itamar", "hundred sockets", "silver sockets", "moses blessed them", "pekudei"), "/art/pekudei-mishkan-accounting-moses-blessing.jpg"),
        (("cloud covered the tent", "glory of the lord filled", "cloud was taken up", "fire was in it by night", "throughout all their journeys", "first day of the first month"), "/art/pekudei-cloud-of-glory-mishkan-completion.jpg"),
        # Parashat Ki Tisa — Half-Shekel Equal Unity, Bronze Laver & Mirrors, Second Tablets & Thirteen Attributes of Mercy
        (("half a shekel", "half-shekel", "machatzit", "rich shall not give more", "poor shall not give less", "census", "twenty gerahs", "ransom for his soul"), "/art/ki-tisa-half-shekel-equal-unity.jpg"),
        (("laver of bronze", "copper laver", "kiyor", "wash their hands and their feet", "mirrors of the", "anointing oil"), "/art/ki-tisa-copper-laver-mirrors.jpg"),
        (("pitched it outside the camp", "everyone who sought the lord", "pillar of cloud would descend", "joshua the son of nun", "did not depart from the tent", "face to face as a man speaks"), "/art/ki-tisa-ohel-moed-seekers-joshua.jpg"),
        (("hew two tablets", "carve two tablets", "second tablets", "luchot sheniyot", "cleft of the rock", "thirteen attributes", "merciful and gracious", "slow to anger", "skin of his face shone"), "/art/ki-tisa-second-tablets-thirteen-attributes.jpg"),
        # Parashat Tetzaveh — Pure Pressed Olive Oil, Choshen of Twelve Gemstones & Robe of Tekhelet, Golden Incense Altar
        (("clear oil", "pressed olives", "beaten olive", "continual lamp", "perpetual lamp", "ner tamid", "katit", "tetzaveh"), "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg"),
        (("breastplate", "choshen", "ephod", "efod", "urim and thummim", "twelve stones", "four rows", "bells of gold", "pomegranates", "robe of the ephod", "me'il", "tzitz", "turban", "priestly garments", "sacred vestments"), "/art/tetzaveh-choshen-breastplate-vestments.jpg"),
        (("altar to burn incense", "incense altar", "sweet incense", "ketoret", "fragrant incense", "burn incense", "golden altar", "horns of it", "mizbeach haketoret"), "/art/tetzaveh-golden-incense-altar-ketoret.jpg"),
        # Parashat Terumah — Gifts of a Willing Heart, Golden Ark & Twelve Showbreads, Authentic Seven-Branched Menorah
        (("willing heart", "heart prompts", "terumah", "contribution", "acacia wood", "blue, purple", "crimson yarn", "dolphin skins", "bezalel", "sanctuary that i may dwell", "dwell among them"), "/art/terumah-willing-heart-gifts.jpg"),
        (("ark of acacia", "make an ark", "poles of acacia", "rings of gold", "mercy seat", "kaporet", "table of acacia", "bread of the presence", "showbread", "lechem hapanim", "frankincense"), "/art/terumah-golden-ark-shulchan.jpg"),
        (("seven lamps", "lampstand", "candlestick", "menorah of pure gold", "pure gold", "almond blossoms", "hammered work", "six branches", "three branches", "ner hama'aravi"), "/art/terumah-seven-branch-menorah.jpg"),
        (("altar of acacia wood", "overlay it with copper", "overlay it with bronze", "courtyard of the tabernacle", "hangings for the courtyard", "hooks of the pillars", "gate of the courtyard"), "/art/terumah-courtyard-altar-linen-hangings.jpg"),
        # Parashat Mishpatim — Compassion in civil law (returning cloak before sunset), helping unload a rival's donkey
        (("garment as a pledge", "by sunset", "sun goes down", "widow or orphan", "oppress a stranger", "creditor", "lend money"), "/art/mishpatim-compassion-cloak-sunset.jpg"),
        (("these are the ordinances", "set before them", "hebrew servant", "go out free", "seventh year", "shulchan aruch", "mishpatim"), "/art/mishpatim-shulchan-aruch-dignity-table.jpg"),
        (("thoroughly healed", "cause him to be healed", "opens a pit", "digs a pit", "does not cover it", "loss of his time", "verapo"), "/art/mishpatim-city-gate-healing-safeguard.jpg"),
        (("gives his neighbor money", "vessels to keep", "stacked grain", "standing grain", "graze in another", "guardian", "shomer"), "/art/mishpatim-faithful-guardian-stewardship.jpg"),
        (("donkey of him who hates", "lying under its burden", "surely help", "stray ox", "enemy's ox", "azov ta'azov", "bribe"), "/art/mishpatim-helping-burdened-donkey.jpg"),
        (("three times a year", "feast of harvest", "feast of ingathering", "choicest first fruits", "ox and your donkey may rest", "seventh year you shall let it rest"), "/art/mishpatim-shemittah-shalosh-regalim-bikkurim.jpg"),
        (("book of the covenant", "twelve pillars", "we will do and obey", "we will do and hear", "na'aseh venishma", "sapphire", "seventy of the elders"), "/art/mishpatim-naaseh-venishma-covenant-sinai.jpg"),
        # Parashat Yitro — Jethro's Counsel of Judges, Encampment at Sinai (Unity), Matan Torah Thunder & Shofar
        (("jethro heard", "gershom", "eliezer", "bowed down and kissed", "eat bread with moses", "blessed be the lord who has delivered", "vayishma"), "/art/yitro-jethro-moses-reunion-meal.jpg"),
        (("jethro", "yitro", "wear away", "morning until evening", "capable men", "men of truth", "chiefs of thousands", "judge the people"), "/art/yitro-counsel-judges-tents.jpg"),
        (("eagles' wings", "kingdom of priests", "holy nation", "treasured possession", "house of jacob", "all that the lord has spoken we will do"), "/art/yitro-kingdom-of-priests-eagles-wings.jpg"),
        (("encamped there before the mountain", "kingdom of priests", "holy nation", "wash their garments", "set bounds", "boundary", "third day", "one heart"), "/art/yitro-encampment-mount-sinai.jpg"),
        (("thunders and lightnings", "thick cloud", "horn grew louder", "blast of the horn", "mountain was altogether in smoke", "matan torah", "i am the lord your god"), "/art/yitro-matan-torah-sinai-shofar.jpg"),
        # Parashat Beshalach — Song of the Sea & Miriam's Timbrels, Manna at Dawn, Water from Rock at Horeb
        (("then sang moses", "az yashir", "song of the sea", "shirat hayam", "timbrel", "tambourine", "miriam the prophetess", "horse and its rider", "i will sing unto the lord"), "/art/beshalach-song-of-the-sea.jpg"),
        (("manna", "man hu", "bread from heaven", "layer of dew", "omer", "coriander seed", "double portion", "quail"), "/art/beshalach-manna-wilderness-dawn.jpg"),
        (("strike the rock", "water shall come out of it", "rephidim", "massah", "meribah", "thirsted there for water", "elders of israel", "well of miriam"), "/art/beshalach-water-from-rock-horeb.jpg"),
        (("marah", "bitter", "waters became sweet", "twelve springs", "seventy palm", "elim", "lord who heals"), "/art/beshalach-elim-twelve-springs-seventy-palms.jpg"),
        # Parashat Bo — Darkness vs Light in Goshen, Sanctifying the New Moon, Exodus at Dawn
        (("thick darkness", "darkness over", "light in their dwellings", "could not see one another", "three days of darkness"), "/art/bo-darkness-light-goshen.jpg"),
        (("this month shall be", "beginning of months", "first month of the year", "hachodesh", "new moon", "rosh chodesh"), "/art/bo-kiddush-hachodesh-new-moon.jpg"),
        (("kneading", "unleavened cakes", "went out of egypt", "departed from rameses", "brought out the children of israel", "journeyed from rameses", "high hand"), "/art/bo-exodus-egypt-dawn.jpg"),
        (("tell your son", "tell your child", "vehigadeta", "what is this", "mah zot", "remembrance between your eyes", "sanctify to me every firstborn"), "/art/bo-vehigadeta-levincha-tefillin-heritage.jpg"),
        # Parashat Vaera — Four Expressions of Redemption, Nile turned to blood, Goshen distinction (Haflayah), Fire inside Hail
        (("four expressions", "bring you out", "rid you", "redeem you", "take you to me", "shortness of spirit", "i appeared", "vaera"), "/art/vaera-four-expressions-redemption.jpg"),
        (("turned to blood", "into blood", "strike the waters", "nile shall", "stretch out your hand over the waters"), "/art/vaera-nile-waters-blood.jpg"),
        (("set apart the land of goshen", "make a distinction", "distinction between my people", "finger of god", "swarms", "pestilence"), "/art/vaera-goshen-light-distinction.jpg"),
        (("hail", "thunder and hail", "fire flashing", "flashing amidst the hail", "barad", "flax and the barley"), "/art/vaera-hail-fire-ice-egypt.jpg"),
        # Parashat Shemot — Pithom/Ramses & midwives, Moses in Nile reeds, Staff at Horeb, Before Pharaoh
        (("pithom", "raamses", "ramses", "midwives", "shiphrah", "shifrah", "puah", "mortar and brick", "taskmasters", "new king arose"), "/art/egypt-bondage-pithom-ramses.jpg"),
        (("papyrus", "bulrushes", "reeds", "wicker basket", "ark of", "his sister stood", "pharaoh's daughter", "drew him out", "batyah", "yocheved"), "/art/moses-basket-nile-reeds.jpg"),
        (("cast it on the ground", "became a serpent", "snake", "put off your shoes", "remove your sandals", "holy ground", "i am that i am", "ehyeh"), "/art/moses-staff-serpent-horeb.jpg"),
        (("rejoice in his heart", "met him at the mountain", "go into the wilderness to meet moses", "zipporah", "jethro his father-in-law"), "/art/shemot-moses-aaron-reunion-horeb.jpg"),
        (("let my people go", "shalach", "moses and aaron", "went in and told pharaoh", "who is the lord", "straw", "bricks", "spokesman"), "/art/moses-aaron-before-pharaoh.jpg"),
        # Parashat Vayechi — Ephraim & Menashe, Twelve Tribes, Issachar/Zebulun & Ben Porat Yosef, Joseph Forgiveness, Hebron Machpelah
        (("ephraim", "manasseh", "menashe", "crossed his hands", "right hand upon", "angel who redeemed"), "/art/jacob-blessing-ephraim-menashe.jpg"),
        (("zebulun", "issachar", "haven of the sea", "fruitful vine", "fruitful bough", "ben porat"), "/art/vayechi-issachar-zebulun-ben-porat-yosef.jpg"),
        (("meant it for good", "spoke kindly", "spoke tenderly", "sustain you and your little ones", "nourish you and your little ones", "am i in the place of god"), "/art/vayechi-joseph-comforts-brothers-forgiveness.jpg"),
        (("gather together", "assemble", "twelve tribes", "lion's whelp", "scepter shall not depart", "blessed them"), "/art/jacob-blessing-twelve-tribes.jpg"),
        (("god will surely remember", "pakod yifkod", "children of machir", "third generation", "hundred and ten years", "bring you up out of this land", "chazak"), "/art/vayechi-joseph-pakod-yifkod-chazak.jpg"),
        (("machpelah", "bury me with my fathers", "buried him in the cave", "carry my bones"), "/art/hebron-machpelah-procession.jpg"),
        # Parashat Vayigash — Judah's plea, Ani Yosef, Pharaoh's wagons, Goshen reunion
        (("approached him", "judah drew near", "let your servant remain", "instead of the lad", "surety for the lad", "vayigash"), "/art/judah-pleads-before-joseph.jpg"),
        (("i am joseph", "ani yosef", "is my father still alive", "send every man out", "preserve life", "could not restrain", "fell upon his brother benjamin"), "/art/joseph-reveals-ani-yosef.jpg"),
        (("wagons", "carts", "agalot", "spirit of jacob", "revived", "joseph is still alive", "eglah arufah"), "/art/pharaoh-wagons-jacob-hebron.jpg"),
        (("beersheba", "fear not to go down", "do not fear going down", "seventy", "threescore and ten", "make of you a great nation"), "/art/vayigash-seventy-souls-beersheba-egypt.jpg"),
        (("goshen", "harnessed his chariot", "made ready his chariot", "fell on his neck", "wept on his neck", "now let me die"), "/art/jacob-joseph-reunion-goshen.jpg"),
        (("jacob blessed pharaoh", "blessed pharaoh", "how many are the days", "hundred and thirty years", "set him before pharaoh"), "/art/vayigash-jacob-blessing-pharaoh-nile.jpg"),
        # Parashat Vayeshev & Miketz — exact chapter-by-chapter visual storytelling
        (("twenty", "silver", "midianite", "merchant", "sold joseph", "sold him"), "/art/joseph-silver-coins-midianites.jpg"),
        (("tore his", "rent his", "sackcloth", "mourned", "refused to be comforted", "wild beast", "dipped the tunic", "slaughtered a kid"), "/art/jacob-torn-coat-hebron.jpg"),
        (("signet", "seal", "cord", "staff", "tamar", "more righteous", "perez", "zerah"), "/art/judah-tamar-signet-staff.jpg"),
        (("potiphar", "left his garment", "fled outside", "master's wife", "caught him by his garment", "sin against god"), "/art/potiphar-house-integrity.jpg"),
        (("cupbearer", "butler", "baker", "three branches", "grapevine", "baskets", "prison", "dungeon", "ward", "pharaoh's cup"), "/art/joseph-prison-dreams.jpg"),
        (("goblet", "divining cup", "silver cup", "benjamin's sack", "youngest", "steward", "tore their clothes"), "/art/benjamin-silver-goblet-sack.jpg"),
        (("spies", "bowed", "prostrated", "recognized his brothers", "money in his sack", "grain sack", "sack", "simeon", "honest men"), "/art/joseph-brothers-grain-sacks.jpg"),
        (("storehouse", "granar", "stored up grain", "sand of the sea", "all the earth came", "buy grain", "famine", "plenty"), "/art/joseph-granaries-famine.jpg"),
        (("nile", "seven ears", "seven cows", "kine", "seven years", "pharaoh dreamed"), "/art/pharaoh-nile-grain-dreams.jpg"),
        (("sheaf", "sheaves", "eleven stars", "sun and moon", "bowing down", "dreamed a dream"), "/art/vayeshev-sheaves-stars.jpg"),
        (("pit", "cistern", "ishmaelite", "spices", "balm", "myrrh", "caravan", "reuben"), "/art/joseph-pit-caravan.jpg"),
        (("coat", "tunic", "ornamented", "many colors", "dothan", "seek my brothers"), "/art/joseph-coat-shechem.jpg"),
        (("joseph", "egypt", "viceroy"), "/art/joseph-egypt.jpg"),
        # Parashat Vayishlach — strictly story-locked to Vayishlach / Esau
        (("peniel", "penuel", "wrestl", "limp", "hip"), "/art/jacob-angel-dawn.jpg"),
        (("esau ran", "fell on his neck", "esau embraced", "reconcil"), "/art/jacob-esau-reunion.jpg"),
        (("four hundred", "400", "seir", "edom", "esau"), "/art/esau-riders-horizon.jpg"),
        (("appease", "herds", "drove", "present for my lord esau"), "/art/jacob-gifts-caravan.jpg"),
        (("ford", "jabbok", "crossed the stream"), "/art/jacob-camp-night.jpg"),
        (("bethel", "pillar", "anointed"), "/art/bethel-altar-stones.jpg"),
        (("bethlehem", "ephrath", "rachel died", "rachel's tomb"), "/art/rachel-road-bethlehem.jpg"),
        # Other Torah & Tanakh stories (strictly anchored to unmistakable terms)
        (("well", "haran", "laban", "rachel"), "/art/rachel-well-haran.jpg"),
        (("ladder", "angels ascending", "stone pillow"), "/art/jacobs-ladder.jpg"),
        (("moriah", "ram in the thicket", "akedah", "binding of isaac"), "/art/akedah-moriah.jpg"),
        (("pirsumei", "eight days", "shamash", "kislev"), "/art/chanukah-window-menorah.jpg"),
        (("chanukah", "hanukkah", "menorah", "lampstand", "olive oil", "maccab"), "/art/chanukah-menorah.jpg"),
        (("shalom bayit", "two candles", "lechem mishneh", "zachor", "shamor"), "/art/shabbat-lights-peace.jpg"),
        (("tabernacle", "mishkan", "cherub", "laver"), "/art/mishkan-tabernacle.jpg"),
        (("jonah", "nineveh", "tarshish"), "/art/jonah-sea.jpg"),
        (("passover", "pesach", "matzah", "seder", "haggadah"), "/art/passover-seder-table.jpg"),
        (("sukkah", "sukkot", "etrog", "lulav"), "/art/sukkot-arba-minim.jpg"),
        (("shabbat", "sabbath", "kiddush", "challah", "seventh day"), "/art/shabbat-table-candles.jpg"),
        (("burning bush", "horeb", "unconsumed"), "/art/burning-bush.jpg"),
        (("red sea", "sea of reeds", "chariots of pharaoh", "parted the sea"), "/art/exodus-sea.jpg"),
        (("sinai", "ten commandments", "two tablets"), "/art/sinai-tablets.jpg"),
        (("rainbow", "flood", "noah's ark", "dove"), "/art/noah-rainbow.jpg"),
        (("stars", "abraham", "sarah"), "/art/abraham-stars.jpg"),
        (("ruth", "boaz", "glean"), "/art/ruth-harvest.jpg"),
        (("king david", "goliath", "psalm"), "/art/david-harp.jpg"),
        (("solomon", "holy temple", "zion"), "/art/solomon-temple.jpg"),
        (("elijah", "still small voice", "mount carmel"), "/art/elijah-horeb.jpg"),
        (("shechem", "hamor", "dinah", "gate of the city", "city gate"), "/art/shechem-valley-gates.jpg"),
        (("hebron", "mamre", "kiryat arba"), "/art/hebron-oaks-mamre.jpg"),
        (("jordan", "gilead", "valley"), "/art/jordan-valley-dawn.jpg"),
        (("canaan", "olive", "vineyard", "pomegranate", "land of"), "/art/canaan-olive-groves.jpg"),
        (("wheat", "harvest", "barley", "field"), "/art/samson-wheat-fields.jpg"),
        (("song", "harp", "lyre", "sing"), "/art/psalms-harp-jerusalem.jpg"),
        (("daniel", "babylon"), "/art/daniel-babylon-window.jpg"),
        (("nehemiah", "walls of jerusalem"), "/art/nehemiah-walls-dawn.jpg"),
        (("shavuot", "first fruits", "bikkurim", "seven species"), "/art/shavuot-bikkurim-basket.jpg"),
        (("shofar", "rosh hashanah", "new year"), "/art/rosh-hashanah-shofar.jpg"),
        (("yom kippur", "atonement", "parochet"), "/art/yom-kippur-white-ark.jpg"),
        (("havdalah", "besamim", "braided candle"), "/art/havdalah-braided-candle.jpg"),
        (("scribe", "sofer", "scroll", "parchment"), "/art/torah-scribe-sofer.jpg"),
        (("galilee", "kinneret", "safed", "night sky"), "/art/galilee-kinneret-stars.jpg"),
        (("desert", "wilderness", "negev", "paran"), "/art/negev-desert-pillars.jpg"),
        (("kotel", "western wall", "jerusalem"), "/art/jerusalem-western-wall-dawn.jpg"),
        (("esther", "shushan", "mordechai", "purim"), "/art/esther-shushan.jpg"),
    ]
    for keys, art_path in keyword_rules:
        if art_path in used:
            continue
        locked = STORY_LOCKED_PARASHA_ARTS.get(art_path)
        if locked and p_slug and p_slug not in locked:
            # Never allow story-locked paintings (e.g. Esau/Jacob reunion, Burning Bush, Red Sea) onto an unrelated Parashah!
            continue
        if any(k in blob for k in keys):
            return art_path, ART_CAPTIONS.get(art_path, "Illuminated Torah Sanctuary Plate")

    if slide.get("kind") == "verse":
        return "", ""

    if fallback_art and fallback_art not in used:
        return fallback_art, ART_CAPTIONS.get(fallback_art, "Illuminated Torah Sanctuary Plate")
    for art_path in get_parasha_safe_gallery(p_slug):
        if art_path not in used:
            return art_path, ART_CAPTIONS.get(art_path, "Illuminated Torah Sanctuary Plate")
    return "", ""


def assign_unique_slide_illustrations(slides: list, parasha_key: str = "", day_index: int = 0, primary_art: str = "") -> list:
    """2-Pass Story-Locked Museum Curator:
    Pass 1: Claim hero plate (slide 0) + exact story-accurate scene matches first.
    Pass 2: Distribute ONLY Parashah-safe museum paintings (curated story plates + timeless Holy Land/Torah scenes)
            across remaining slides — ZERO duplicates AND ZERO off-story mismatches (no hugging brothers in Vayeshev!).
    """
    used = set()
    p_slug = (parasha_key or "").lower().strip().replace(" ", "-")
    day_fallback = primary_art or "/art/jerusalem-scroll.jpg"
    week_seed = sum((i + 1) * ord(ch) for i, ch in enumerate(p_slug or "torah"))

    # Pass 1: Hero slide + exact semantic matches (strictly story-locked!)
    for idx, sl in enumerate(slides):
        if idx == 0 and day_fallback and day_fallback not in used:
            art_path = day_fallback
            art_cap = ART_CAPTIONS.get(art_path, "Illuminated Torah Sanctuary Plate")
        else:
            art_path, art_cap = select_slide_illustration(sl, parasha_key=p_slug, fallback_art=day_fallback, used_arts=used)
        if art_path:
            used.add(art_path)
        sl["art"] = art_path
        sl["art_caption"] = art_cap

    # Pass 2: Pull ONLY from this Parashah's curated safe gallery (never unrelated story paintings!)
    safe_gallery = get_parasha_safe_gallery(p_slug)
    remaining_pool = [a for a in safe_gallery if a not in used]
    if remaining_pool:
        # Keep the top curated story plates prioritized first, only gently rotating timeless landscapes by day
        story_priority = set(PARASHA_CURATED_EXTRAS.get(p_slug, []))
        top_story = [a for a in remaining_pool if a in story_priority]
        landscapes = [a for a in remaining_pool if a not in story_priority]
        if landscapes:
            rot = (int(day_index or 0) * 5 + week_seed) % len(landscapes)
            landscapes = landscapes[rot:] + landscapes[:rot]
        remaining_pool = top_story + landscapes
    pool_iter = iter(remaining_pool)

    for sl in slides:
        if not sl.get("art"):
            nxt = next(pool_iter, "")
            if nxt and nxt not in used:
                used.add(nxt)
                sl["art"] = nxt
                sl["art_caption"] = ART_CAPTIONS.get(nxt, "Illuminated Torah Sanctuary Plate")
    try:
        import art_explanations
        for sl in slides:
            if sl.get("art"):
                sl["art_explain"] = art_explanations.get_art_explanation(sl["art"])
    except Exception:
        pass
    return slides

DAY_VISUAL_PALETTES = [
    {"mood": "Dawn Awakening · Day 1 of Creation (Light)", "accent": "#e4bc69", "glow": "rgba(228,188,105,0.22)", "border": "rgba(228,188,105,0.58)"},
    {"mood": "Journey & Calling · Day 2 (Firmament)", "accent": "#60a5fa", "glow": "rgba(96,165,250,0.22)", "border": "rgba(96,165,250,0.56)"},
    {"mood": "Ki Tov · Doubly Blessed · Day 3", "accent": "#f59e0b", "glow": "rgba(245,158,11,0.22)", "border": "rgba(245,158,11,0.58)"},
    {"mood": "Celestial Luminaries · Day 4 (Sun & Moon)", "accent": "#2dd4bf", "glow": "rgba(45,212,191,0.22)", "border": "rgba(45,212,191,0.55)"},
    {"mood": "Living Abundance · Day 5 (Blessing)", "accent": "#4ade80", "glow": "rgba(74,222,128,0.20)", "border": "rgba(74,222,128,0.54)"},
    {"mood": "Erev Shabbat · Preparing the Sanctuary · Day 6", "accent": "#f472b6", "glow": "rgba(244,114,182,0.20)", "border": "rgba(244,114,182,0.55)"},
    {"mood": "Shabbat Shalom · Crown of Sacred Rest · Day 7", "accent": "#fde047", "glow": "rgba(253,224,71,0.25)", "border": "rgba(253,224,71,0.68)"},
]

# Guaranteed 7 distinct artworks per week (never the same hero painting two days in a row!)
_DAY_FALLBACK_ARTS = [
    "/art/jacobs-ladder.jpg",
    "/art/abraham-stars.jpg",
    "/art/elijah-horeb.jpg",
    "/art/sinai-tablets.jpg",
    "/art/promised-land.jpg",
    "/art/jerusalem-scroll.jpg",
    "/art/creation-shabbat.jpg",
]


def select_daily_visual_theme(parasha_key: str = "", day_index: int = 0, date_iso: str = "", primary_art: str = "", aliyah_text: str = "") -> dict:
    """Select a DISTINCT illuminated painting + color atmosphere for every day & week so advancing days always looks fresh!"""
    d_idx = max(0, min(6, int(day_index or 0)))
    pal = DAY_VISUAL_PALETTES[d_idx]
    slug = (parasha_key or "").lower().replace(" ", "-")

    # Compute a stable week seed from parasha slug so different weeks get different galleries too!
    week_seed = sum((i + 1) * ord(ch) for i, ch in enumerate(slug or "torah"))

    # Guarantee 7 COMPLETELY DISTINCT hero paintings across Sun..Sat (never the same image on two days of a week!)
    shabbat_pool = ["/art/shabbat-table-candles.jpg", "/art/creation-shabbat.jpg", "/art/solomon-temple.jpg"]
    shabbat_art = shabbat_pool[week_seed % len(shabbat_pool)]
    if slug in PARASHA_STORY_ARTS and len(PARASHA_STORY_ARTS[slug]) == 7:
        chosen_art = PARASHA_STORY_ARTS[slug][d_idx]
    elif d_idx == 6:
        chosen_art = shabbat_art
    else:
        safe_pool = get_parasha_safe_gallery(slug) or ALL_ILLUMINATED_ARTS
        day0_pool = [a for a in safe_pool if a != shabbat_art] or safe_pool
        day0_art = primary_art if (primary_art in day0_pool) else day0_pool[week_seed % len(day0_pool)]
        if d_idx == 0:
            chosen_art = day0_art
        else:
            mid_pool = [a for a in safe_pool if a not in (day0_art, shabbat_art)]
            offset = week_seed % len(mid_pool)
            rotated = mid_pool[offset:] + mid_pool[:offset]
            chosen_art = rotated[(d_idx - 1) % len(rotated)]

    return {
        "art": chosen_art,
        "art_caption": ART_CAPTIONS.get(chosen_art, "Illuminated Torah Sanctuary Plate"),
        "day_mood": pal["mood"],
        "day_accent": pal["accent"],
        "day_glow": pal["glow"],
        "day_border": pal["border"],
        "day_index": d_idx,
    }
