#!/usr/bin/env python3
"""Shul.OS — Thoughtful, Explanatory Museum Study Guide for Every Torah Illustration.

Every painting in Shul.OS carries built-in Torah symbolism, visual details to notice,
classical Orthodox commentary (Rashi, Ramban, Midrash Rabbah, Or HaChaim, Chassidus/Chabad.org),
and a memorable Shabbat-table takeaway — turning each slide from decoration into living Torah education.
"""
from __future__ import annotations

from typing import Any, Dict

ART_EXPLANATIONS: Dict[str, Dict[str, Any]] = {
    "/art/vayeshev-sheaves-stars.jpg": {
        "title": "Joseph's Twin Dreams — Sheaves on Earth & Stars in Heaven",
        "verse_anchor": "Genesis 37:7–9",
        "hotspots": [
            {"x": 50, "y": 64, "icon": "🌾", "label": "The Upright Sheaf", "detail": "Joseph's sheaf rises tall in the harvest field — symbolizing honest work that feeds and sustains the physical world."},
            {"x": 24, "y": 72, "icon": "🤝", "label": "Bowing Surrounding Sheaves", "detail": "The surrounding sheaves bow inward, foreshadowing how Joseph's leadership will one day rescue his entire family from famine."},
            {"x": 54, "y": 24, "icon": "✨", "label": "Celestial Arc of Stars & Moon", "detail": "The second dream lifts the exact same scene into heaven — uniting earthly bread (wheat) with spiritual vision (stars)."},
        ],
        "visual_details": [
            "Tall central wheat sheaf surrounded by bowing sheaves in the harvest field — represents sustaining the physical world with bread and integrity (Genesis 37:7).",
            "Celestial arc of stars, crescent moon & setting sun arching across the twilight sky — mirrors the earthly harvest in spiritual elevation (Genesis 37:9).",
            "Horizon line joining field and cosmos — Chassidus teaches that Joseph's mission was uniting material work (wheat) with heavenly consciousness (stars).",
        ],
        "torah_meaning": "Rashi explains why Joseph dreamed twice — first of grain, then of celestial bodies: his leadership would not be mere political power, but physical sustenance (grain in Egypt) guided by unwavering spiritual clarity.",
        "takeaway": "Every practical task we do honestly on earth can shine like a star in heaven.",
    },
    "/art/joseph-pit-caravan.jpg": {
        "title": "The Empty Cistern & the Caravan of Fragrant Spices",
        "verse_anchor": "Genesis 37:24–25",
        "hotspots": [
            {"x": 28, "y": 68, "icon": "🪨", "label": "The Dry Stone Cistern", "detail": "'There was no water in it' (Gen 37:24) — Rashi teaches that where Torah ('water') is missing, danger creeps in."},
            {"x": 70, "y": 54, "icon": "🐪", "label": "Caravan of Fragrant Spices", "detail": "Ishmaelite traders normally carried foul tar — G-d arranged sweet spices, balm & myrrh so Joseph would travel in dignity."},
            {"x": 54, "y": 24, "icon": "☀️", "label": "Sunbeams of Hidden Providence", "detail": "Golden light breaking over the ridge shows Hashgachah Pratit — loving Divine care quietly working inside hard moments."},
        ],
        "visual_details": [
            "Dry stone cistern in the foreground — Rashi (citing Shabbat 22a) notes: 'There was no water in it, yet Torah is compared to water.'",
            "Camel caravan carrying aromatic spices, balm & resin — normally Ishmaelite traders carried foul-smelling pitch and kerosene.",
            "Golden sunlight piercing the desert ridge — symbolizes hidden Hashgachah Pratit (Divine Providence) cushioning Joseph's journey.",
        ],
        "torah_meaning": "Rashi highlights why the Torah pauses to list the caravan's cargo (spices, balm, lotus): G-d arranged for Joseph to travel alongside pleasant fragrances rather than foul odors — proving that even inside our hardest chapters, loving Providence is quietly active.",
        "takeaway": "Even when the path feels unexpected, look closely — small mercies are woven into every step.",
    },
    "/art/chanukah-window-menorah.jpg": {
        "title": "Pirsumei Nisa — The Chanukah Menorah Illuminating the Night",
        "verse_anchor": "Talmud Shabbat 21b · Numbers 8:2",
        "hotspots": [
            {"x": 50, "y": 32, "icon": "🕯️", "label": "Raised Central Shamash", "detail": "The 'helper candle' stands higher to serve and kindle all eight flames — true greatness elevates others without losing its own light."},
            {"x": 36, "y": 46, "icon": "🔥", "label": "Eight Growing Flames", "detail": "We add one flame every night (Ma'alin BaKodesh) — in holiness, yesterday's light is never enough for today."},
            {"x": 76, "y": 58, "icon": "❄️", "label": "Window Facing the Winter Street", "detail": "Placed right by the window for Pirsumei Nisa — Torah warmth shines outward to brighten the darkest winter night."},
        ],
        "visual_details": [
            "Placed right at the window facing the dark street — fulfills Pirsumei Nisa (publicizing the miracle outward into the world).",
            "Eight branches plus one elevated Shamash — teaches that we grow in holiness every single night (Ma'alin BaKodesh), never standing still.",
            "Warm amber glow piercing deep winter blue — a single small flame dispels a vast room of darkness.",
        ],
        "torah_meaning": "The Lubavitcher Rebbe emphasizes why the Chanukah lamp is placed specifically at the doorway or window facing outside: Torah light is not meant to stay private — it warms the street outside when winter is darkest.",
        "takeaway": "You never fight darkness with a stick; you simply add one more steady candle of light.",
    },
    "/art/shabbat-lights-peace.jpg": {
        "title": "Shalom Bayit — Two Candles, Two Challot & Kiddush Cup",
        "verse_anchor": "Exodus 20:8 · Deuteronomy 5:12 · Shabbat 23b",
        "hotspots": [
            {"x": 28, "y": 36, "icon": "🕯️", "label": "Two Shabbat Flames", "detail": "Zachor ('Remember') & Shamor ('Guard') — bringing Shalom Bayit (peace & clarity) into the home before sunset."},
            {"x": 56, "y": 66, "icon": "🍞", "label": "Two Covered Challot (Lechem Mishneh)", "detail": "Recalls the double Friday portion of desert manna wrapped in dew above and below — gratitude for abundance."},
            {"x": 76, "y": 52, "icon": "🍷", "label": "Silver Kiddush Cup", "detail": "Sanctifies time itself with joy, transforming an ordinary Friday table into a miniature Sanctuary (Mikdash Me'at)."},
        ],
        "visual_details": [
            "Two bright flames — correspond to 'Zachor' (Remember the Shabbat) and 'Shamor' (Guard the Shabbat), spoken in a single Divine utterance.",
            "Two braided challot under an embroidered cover (Lechem Mishneh) — recalls the double portion of manna that fell every Friday in the desert, covered by dew above and below.",
            "Silver Kiddush cup — sanctifies time itself with joy and gratitude before the meal begins.",
        ],
        "torah_meaning": "The Talmud (Shabbat 23b) teaches that Shabbat candles bring Shalom Bayit — peace and clarity inside the home — transforming an ordinary Friday table into a miniature Sanctuary (Mikdash Me'at).",
        "takeaway": "When we pause to light the candles, time stops rushing and peace enters the room.",
    },
    "/art/joseph-coat-shechem.jpg": {
        "title": "The Striped Tunic (Ketonet Passim) in the Valley of Shechem",
        "verse_anchor": "Genesis 37:3, 14",
        "hotspots": [
            {"x": 32, "y": 58, "icon": "🧥", "label": "The Multi-Colored Tunic", "detail": "Jacob's tender gift to Joseph — yet the Talmud (Shabbat 10b) warns how visible favoritism can spark family jealousy."},
            {"x": 58, "y": 42, "icon": "🌄", "label": "Open Valley of Shechem", "detail": "Here Joseph wandered searching for his brothers, answering 'Et Achai Anochi Mevakesh — I seek my brothers.'"},
            {"x": 78, "y": 66, "icon": "🌇", "label": "Long Afternoon Shadows", "detail": "Marks the quiet turning point before Joseph's descent to Egypt reshapes the destiny of Israel."},
        ],
        "visual_details": [
            "Richly woven multi-colored tunic — signifies Jacob's deep affection and also warns how visible favoritism can spark sibling tension.",
            "Open valley of Shechem — the historic crossroads where Joseph walked alone seeking 'my brothers' (Et Achai Anochi Mevakesh).",
            "Long afternoon shadows — hints at the turning point about to reshape the entire Jewish family's destiny.",
        ],
        "torah_meaning": "The Talmud (Shabbat 10b) draws a timeless family lesson from the Ketonet Passim: a mere strip of fine wool sparked jealousy that led to Egypt — reminding parents to treasure every child's distinct gift with balanced love.",
        "takeaway": "Honor every person's unique color without ever making another feel unseen.",
    },
    "/art/joseph-silver-coins-midianites.jpg": {
        "title": "Twenty Pieces of Silver & the Road to Egypt",
        "verse_anchor": "Genesis 37:28",
        "hotspots": [
            {"x": 26, "y": 78, "icon": "🪙", "label": "Twenty Silver Coins", "detail": "Sold by his own brothers for twenty pieces of silver — the price of envy that could never erase Joseph's soul."},
            {"x": 74, "y": 48, "icon": "🐪", "label": "Caravan Crossing Dothan Ridge", "detail": "Midianite and Ishmaelite merchants carrying Joseph toward Egypt — unknowingly transporting the future savior of the world."},
            {"x": 52, "y": 26, "icon": "🌥️", "label": "Amber Dusk Over the Valley", "detail": "Even when human choices darken the sky, Providence already sees the sunrise waiting twenty-two years ahead."},
        ],
        "visual_details": [
            "Twenty gleaming silver shekels on a weathered stone ledge — recalls the exact price paid in Dothan when sibling jealousy overtook brotherhood (Genesis 37:28).",
            "Distant spice caravan winding westward toward Egypt — what looked like exile was actually G-d sending a provider ahead before famine struck.",
            "Towering amber and indigo clouds at dusk — captures the tension between human pain and hidden Divine redemption.",
        ],
        "torah_meaning": "Joseph later tells his brothers (Genesis 45:5): 'Do not grieve that you sold me here, for G-d sent me ahead of you to preserve life.' Chassidus teaches that every descent (Yeridah) carries the hidden seed of a higher ascent (Aliyah).",
        "takeaway": "What looks like an unfair detour today may be the exact road preparing you to help others tomorrow.",
    },
    "/art/jacob-torn-coat-hebron.jpg": {
        "title": "Jacob's Tent in Hebron — Grief Sustained by a Single Lamp",
        "verse_anchor": "Genesis 37:33–35",
        "hotspots": [
            {"x": 34, "y": 68, "icon": "🧥", "label": "The Torn Royal Tunic", "detail": "Jacob recognizes the striped coat and refuses to be comforted — Rashi notes a heart cannot be comforted over someone who is truly still alive!"},
            {"x": 59, "y": 68, "icon": "🪔", "label": "Single Flickering Clay Lamp", "detail": "Even in Jacob's twenty-two years of sorrow, the quiet lamp of faith inside his Hebron tent never goes completely out."},
            {"x": 50, "y": 26, "icon": "🌌", "label": "Starlit Oaks of Hebron", "detail": "Through the open tent flap, the stars of Abraham's covenant still shine — promising reunion is coming."},
        ],
        "visual_details": [
            "Torn multi-colored tunic resting on a cedar chest — marks the heartbreaking moment Jacob believed Joseph was lost (Genesis 37:33).",
            "Single warm clay oil lamp glowing beside it — symbolizes the quiet spark of Emunah (faith) that endures through twenty-two years of uncertainty.",
            "Ancient oaks of Hebron visible beneath a velvet starry sky — recalls the eternal covenant made with Abraham, Isaac, and Jacob.",
        ],
        "torah_meaning": "Rashi explains why Jacob 'refused to be comforted' (Genesis 37:35): the human heart naturally finds consolation over the departed, yet cannot be comforted for one who is alive — Jacob's soul quietly sensed Joseph still lived!",
        "takeaway": "Keep a single lamp burning in dark seasons — hope often knows the truth before our eyes can see it.",
    },
    "/art/judah-tamar-signet-staff.jpg": {
        "title": "Signet, Cord & Staff — Judah's Courage to Admit the Truth",
        "verse_anchor": "Genesis 38:18, 26",
        "hotspots": [
            {"x": 55, "y": 70, "icon": "💍", "label": "Royal Signet Seal & Crimson Cord", "detail": "Tamar sent Judah's own pledges quietly rather than shaming him publicly — Talmud Sotah 10b derives from her that one must never humiliate another person."},
            {"x": 76, "y": 54, "icon": "🦯", "label": "The Shepherd's Staff", "detail": "Judah immediately spoke three historic words: 'Tzadkah Mimeni — She is more righteous than I!' — earning eternal leadership."},
            {"x": 28, "y": 28, "icon": "🌅", "label": "Dawn Over the Hills of Bethlehem", "detail": "From Judah and Tamar's courage springs the royal line of King David and the timeless light of Moshiach."},
        ],
        "visual_details": [
            "Carved golden signet ring and twisted crimson cord — the personal tokens Tamar returned discreetly to awaken Judah's conscience.",
            "Smooth olive-wood staff resting on sunlit Judean stone — emblem of true leadership earned through honesty and accountability.",
            "Golden sunrise warming the terraced hills of Bethlehem — hints at King David, born from this very chapter of courage and repair.",
        ],
        "torah_meaning": "The Sages teach that Judah won the eternal crown of kingship (and the name 'Yehudi' / Jew) the very instant he chose truth over ego and declared publicly: 'She is right; I was wrong' (Genesis 38:26).",
        "takeaway": "Admitting a mistake with honesty doesn't weaken leadership — it is what makes someone worthy to lead.",
    },
    "/art/potiphar-house-integrity.jpg": {
        "title": "The Cloak Left Behind — Choosing Integrity When No One Watches",
        "verse_anchor": "Genesis 39:9–12",
        "hotspots": [
            {"x": 24, "y": 72, "icon": "🧣", "label": "The Cloak Left on the Floor", "detail": "Joseph left his garment behind and fled outside (Gen 39:12) — showing that walking away cleanly is the bravest victory."},
            {"x": 74, "y": 44, "icon": "🚪", "label": "Doorway Opening Into Sunlight", "detail": "Choosing inner freedom over a golden trap — the Talmud (Sotah 36b) says Joseph pictured his father Jacob's face at the window."},
            {"x": 42, "y": 30, "icon": "🏛️", "label": "Palace Columns of Egypt", "detail": "Far from home and family, Joseph proved that Jewish character shines brightest when tested in private."},
        ],
        "visual_details": [
            "Fine linen cloak abandoned upon the marble floor — Joseph literally left his outer garment rather than compromise his inner integrity.",
            "Tall arched doorway opening out into brilliant Egyptian morning sunlight — symbolizes stepping cleanly away from temptation into moral clarity.",
            "Grand carved sandstone columns — shows that real nobility isn't measured by palace walls, but by self-mastery.",
        ],
        "torah_meaning": "From this single moment of quiet moral courage in Potiphar's house, Joseph earned the eternal title 'Yosef HaTzaddik' (Joseph the Righteous) — proving that who we are when nobody is watching defines our whole life.",
        "takeaway": "Real strength is knowing when to walk out the door with your conscience clean.",
    },
    "/art/joseph-prison-dreams.jpg": {
        "title": "Sunlight in the Dungeon — Listening to Another Person's Sadness",
        "verse_anchor": "Genesis 40:6–18",
        "hotspots": [
            {"x": 22, "y": 26, "icon": "☀️", "label": "Diagonal Sunbeam in Stone Vault", "detail": "Even unfairly imprisoned, Joseph noticed two sad faces and asked, 'Why do you look troubled today?' — that single act of empathy freed him!"},
            {"x": 44, "y": 56, "icon": "🍇", "label": "Silver Chalice & Blossoming Vine", "detail": "The royal cupbearer's dream of budding grapevine branches — Joseph saw hope and restoration in three days."},
            {"x": 64, "y": 62, "icon": "🧺", "label": "Three Woven Bread Baskets", "detail": "The royal baker's dream — Joseph spoke truth gently while reminding both officers that 'interpretations belong to G-d.'"},
        ],
        "visual_details": [
            "Gleaming royal chalice entwined with a blossoming grapevine — depicts the chief cupbearer's vivid dream (Genesis 40:9–10).",
            "Three stacked woven baskets of golden bread — depicts the chief baker's dream interpreted with quiet spiritual clarity.",
            "Warm diagonal sunbeam piercing a stone prison chamber — illustrates how Joseph brought kindness and light even into a dungeon.",
        ],
        "torah_meaning": "Chassidic masters point out that Joseph's rise to Viceroy of Egypt began with one tiny question in prison (Genesis 40:7): 'Why are your faces downcast today?' Despite his own unjust suffering, he still noticed someone else's pain.",
        "takeaway": "When you feel stuck in your own hard chapter, lifting someone else's spirit often opens your own door.",
    },
    "/art/pharaoh-nile-grain-dreams.jpg": {
        "title": "Golden Harvest by the Nile — Foresight in Abundance",
        "verse_anchor": "Genesis 41:5–7, 34–36",
        "hotspots": [
            {"x": 78, "y": 40, "icon": "🌾", "label": "Radiant Golden Ears of Grain", "detail": "Evokes Pharaoh's dream of seven lush years of plenty — good times are a gift entrusted to us to prepare wisely."},
            {"x": 40, "y": 64, "icon": "🌊", "label": "Calm Shimmering Nile Waters", "detail": "Egypt worshiped the Nile as its source of wealth, yet Joseph stood before Pharaoh and declared: 'It is not me — G-d will answer!'"},
            {"x": 68, "y": 60, "icon": "🏛️", "label": "Distant Royal Granaries", "detail": "Joseph didn't just interpret the dream — he offered a practical plan to store grain during abundance and save an entire region from famine."},
        ],
        "visual_details": [
            "Tall sunlit ears of ripe golden wheat in the foreground — evokes Pharaoh's dream of seven years of abundant harvest (Genesis 41:5).",
            "Calm sunlit Nile waters lined with palms — the lifeline of ancient Egypt, reminding us all blessing flows from Heaven.",
            "Stone granaries gleaming on the distant bank — symbolizes practical wisdom: turning spiritual insight into real-world preparation.",
        ],
        "torah_meaning": "The Lubavitcher Rebbe draws a living lesson from Miketz: during years of spiritual and material abundance, we intentionally store warmth, Torah, and kindness so we can nourish both ourselves and others during lean seasons.",
        "takeaway": "True wisdom turns a dream into a practical plan that feeds others.",
    },
    "/art/joseph-granaries-famine.jpg": {
        "title": "Joseph's Royal Granaries — Sustaining the World in Famine",
        "verse_anchor": "Genesis 41:47–57",
        "hotspots": [
            {"x": 23, "y": 55, "icon": "⚖️", "label": "Royal Storehouses & Bronze Scales", "detail": "Joseph gathered one-fifth of every harvest across seven years of plenty, storing grain 'like the sand of the sea' (Gen 41:49) and weighing honest measures for every household."},
            {"x": 61, "y": 37, "icon": "👑", "label": "Zaphenath-Paneah — Calm Stewardship", "detail": "Joseph overlooks the courtyard in fine linen and a gold collar — turning prophetic insight into disciplined daily service for millions."},
            {"x": 86, "y": 52, "icon": "🐪", "label": "Caravans Arriving From Every Land", "detail": "'And all the earth came to Egypt to buy grain from Joseph' (Gen 41:57) — drawing Jacob's sons down the road that will heal the whole family."},
        ],
        "visual_details": [
            "Sunlit limestone granaries overflowing with sheaves, sacks, and scribes weighing grain on bronze scales — shows careful stewardship during the seven years of plenty.",
            "Joseph directing from the stone balcony in white linen — illustrates Torah leadership that prepares calmly before hardship arrives.",
            "Caravans winding across the golden desert hills toward Egypt — fulfills Genesis 41:57 as hungry families from Canaan and beyond seek sustenance.",
        ],
        "torah_meaning": "Rashi explains that Joseph stored each city's grain in its own local soil so it would not rot — teaching that spiritual resilience grows best when anchored in the community and heritage right where we live.",
        "takeaway": "Preparation in bright seasons is how we become a lifeline for others in lean ones.",
    },
    "/art/joseph-brothers-grain-sacks.jpg": {
        "title": "The Brothers Bow in Egypt — Silver in the Grain Sacks",
        "verse_anchor": "Genesis 42:6–28",
        "hotspots": [
            {"x": 18, "y": 49, "icon": "👑", "label": "Joseph Recognizes His Brothers", "detail": "'Joseph recognized his brothers, but they did not recognize him' (Gen 42:8) — he held back tears and tested whether their hearts had truly changed."},
            {"x": 50, "y": 56, "icon": "🌾", "label": "The Dream of the Sheaves Fulfilled", "detail": "Bowing humbly before Egypt's viceroy, the brothers unknowingly fulfill Joseph's childhood dream — and confess their regret for how they once treated him (Gen 42:21)."},
            {"x": 86, "y": 65, "icon": "🪙", "label": "Silver Coins in the Open Wheat Sack", "detail": "Joseph secretly returned every brother's silver into his grain sack (Gen 42:25), stirring their conscience toward complete honesty and teshuvah."},
        ],
        "visual_details": [
            "Seated viceroy in white linen and gold chain of office — Joseph composed yet deeply moved as he beholds his brothers after twenty-two years.",
            "Bearded shepherd brothers bowing in the sunlit stone court — fulfills the childhood dream of bowing sheaves while awakening quiet remorse.",
            "Open burlap grain sacks on the steps revealing bright silver coins — marks the astonishing discovery that turns a grain errand into a moral awakening.",
        ],
        "torah_meaning": "Ramban explains that Joseph did not seek revenge; he orchestrated a careful spiritual mirror so his brothers could confront their past guilt, choose brotherhood over jealousy, and heal the Twelve Tribes forever.",
        "takeaway": "True leadership doesn't punish yesterday's mistakes — it creates space for real growth and healing.",
    },
    "/art/benjamin-silver-goblet-sack.jpg": {
        "title": "The Silver Goblet in Benjamin's Sack — Solidarity Tested",
        "verse_anchor": "Genesis 44:1–17",
        "hotspots": [
            {"x": 21, "y": 31, "icon": "🌅", "label": "The Dawn Gates of Egypt", "detail": "'When the morning dawned, the men were sent away' (Gen 44:3) — barely past the city walls, the steward overtook them for the ultimate test of brotherhood."},
            {"x": 52, "y": 53, "icon": "🏆", "label": "The Silver Goblet (Gavia)", "detail": "Discovered inside Benjamin's grain sack (Gen 44:12) — Joseph recreated the exact test of favoring Rachel's son to see if they would abandon him or defend him."},
            {"x": 74, "y": 46, "icon": "🤝", "label": "Judah & the Brothers Stand United", "detail": "Not one brother walked away to save himself — Judah stepped forward and all tore their garments and returned together (Gen 44:13), proving complete teshuvah."},
        ],
        "visual_details": [
            "Sandstone gates of Egypt silhouetted against a glowing sunrise road — marks the dramatic morning intercept right outside the city.",
            "Kneeling royal steward lifting the embossed silver goblet from spilled golden wheat — the climactic turning point of Parashat Miketz.",
            "Judah stepping protectively forward as the older brothers rally around young Benjamin — reverses the betrayal of Joseph with unbreakable unity.",
        ],
        "torah_meaning": "Maimonides (Hilchot Teshuvah 2:1) defines complete repentance as facing the exact same test again and choosing differently. Years earlier they abandoned Rachel's elder son; here every brother risks his own freedom for Rachel's youngest.",
        "takeaway": "Real teshuvah isn't just regretting the past — it's standing up for each other when the same test returns.",
    },
    "/art/joseph-egypt.jpg": {
        "title": "Joseph the Viceroy — Storing Grain & Wisdom in Egypt",
        "verse_anchor": "Genesis 41:41–49",
        "hotspots": [
            {"x": 28, "y": 44, "icon": "🏛️", "label": "Egyptian Palace Columns", "detail": "Joseph rose from dungeon to viceroy yet never traded away his Hebrew conscience or faith."},
            {"x": 54, "y": 66, "icon": "🌾", "label": "Overflowing Royal Granaries", "detail": "Foresight during seven years of plenty prepared food to sustain Egypt and his entire family."},
            {"x": 74, "y": 28, "icon": "☀️", "label": "Sunlight Streaming Inward", "detail": "Reflects Pharaoh's astonished words: 'Can we find another man like this, in whom is the Spirit of G-d?'"},
        ],
        "visual_details": [
            "Grand Egyptian stone columns bathed in golden light — shows Joseph rising from dungeon to palace without losing his Hebrew identity.",
            "Overflowing granaries — symbolizes foresight during years of plenty so families survive years of scarcity.",
            "Warm sunlight streaming inward — reflects the Torah's description: 'A man in whom is the Spirit of G-d.'",
        ],
        "torah_meaning": "Chassidic masters point out that Joseph kept his faith intact in the heart of Egyptian splendor — proving that holiness isn't limited to quiet study halls; it shines brightest in real-world responsibility.",
        "takeaway": "Use seasons of abundance wisely so you can become a source of nourishment for others.",
    },
    "/art/creation-shabbat.jpg": {
        "title": "Bereshit — Light Breaking Across Creation Toward Shabbat",
        "verse_anchor": "Genesis 1:1–2:3",
        "hotspots": [
            {"x": 50, "y": 28, "icon": "🌅", "label": "First Light (Yehi Or)", "detail": "Radiant golden dawn parting deep indigo — evoking the very first spoken word of Creation."},
            {"x": 28, "y": 60, "icon": "🌊", "label": "Order Emerging From Mist", "detail": "Six days of purposeful building separating sky, sea, and life with harmony."},
            {"x": 74, "y": 66, "icon": "🕊️", "label": "Horizon of Shabbat Rest", "detail": "The still, glassy Seventh Day — the palace in time built to crown the entire universe."},
        ],
        "visual_details": [
            "Radiant golden dawn parting deep indigo waters — evokes 'Yehi Or' (Let there be light), the very first spoken word of Creation.",
            "Order emerging from mist into sky and sea — reflects the Six Days of purposeful building.",
            "Still, glassy horizon — points to the Seventh Day (Shabbat), the crown and purpose of the entire universe.",
        ],
        "torah_meaning": "Rashi's opening words on the Torah explain that Creation belongs to G-d as a purposeful home for goodness and justice — and Shabbat is the palace in time built to complete it.",
        "takeaway": "Every morning is a fresh invitation to partner in bringing order and light to the world.",
    },
    "/art/noah-rainbow.jpg": {
        "title": "The Covenant of the Rainbow Over Renewed Earth",
        "verse_anchor": "Genesis 9:12–16",
        "hotspots": [
            {"x": 50, "y": 26, "icon": "🌈", "label": "Bow Turned Upward in Peace", "detail": "Ramban notes the warrior's bow points away from earth — Heaven laying down its weapon in lasting mercy."},
            {"x": 28, "y": 62, "icon": "🌿", "label": "Renewed Sunlit Hills", "detail": "The world washed clean and entrusted anew to human stewardship and kindness."},
            {"x": 72, "y": 68, "icon": "🌊", "label": "Mirror of Eternal Promise", "detail": "Calm water reflecting Heaven's universal covenant with every living creature on earth."},
        ],
        "visual_details": [
            "Seven-hued rainbow arcing out of retreating storm clouds — a warrior's bow turned upward, symbolizing peace instead of destruction.",
            "Sunlit green hills emerging from mist — shows the world washed clean and given a fresh beginning.",
            "Calm reflecting water — mirrors heaven's enduring promise to every living creature.",
        ],
        "torah_meaning": "Ramban notes that the rainbow's curve points away from earth toward heaven — like a king laying down his bow as an eternal sign of mercy and partnership with humanity.",
        "takeaway": "After every storm, the very clouds that brought rain become the canvas for the rainbow.",
    },
    "/art/abraham-stars.jpg": {
        "title": "Abraham Beneath the Countless Stars — Lech Lecha",
        "verse_anchor": "Genesis 15:5",
        "hotspots": [
            {"x": 50, "y": 24, "icon": "✨", "label": "Countless Desert Stars", "detail": "G-d's promise to Abraham: 'Look toward heaven and count the stars — so shall your descendants be.'"},
            {"x": 26, "y": 64, "icon": "🏜️", "label": "Rising Above Fatalism", "detail": "Rashi (Shabbat 156a) teaches 'G-d took him outside' meant prayer and kindness rise above destiny."},
            {"x": 74, "y": 68, "icon": "🏮", "label": "Open-Door Tent Lantern", "detail": "Recalls Abraham's hospitality (Hachnasat Orchim) welcoming travelers from all four directions."},
        ],
        "visual_details": [
            "Vast canopy of uncountable stars over desert dunes — G-d's promise: 'Look now toward heaven and count the stars... so shall your descendants be.'",
            "Quiet desert horizon — shows Abraham stepping beyond narrow calculations into boundless faith (Emunah).",
            "Warm lantern glow in the tent below — recalls Abraham's open-door hospitality (Hachnasat Orchim) on all four sides.",
        ],
        "torah_meaning": "Rashi (citing Shabbat 156a) teaches that 'G-d took him outside' meant lifting Abraham above astrological limitation: Israel is not bound by fatalism, for prayer, mitzvot, and kindness rise above the stars.",
        "takeaway": "Step outside your limits and look up — your potential is larger than today's horizon.",
    },
    "/art/akedah-moriah.jpg": {
        "title": "Mount Moriah at Dawn — The Ram in the Thicket",
        "verse_anchor": "Genesis 22:13–14",
        "hotspots": [
            {"x": 52, "y": 26, "icon": "🌅", "label": "Dawn Over Mount Moriah", "detail": "The exact mountain summit where the Holy Temple in Jerusalem would later stand."},
            {"x": 34, "y": 64, "icon": "🐏", "label": "The Ram in the Thicket", "detail": "Becomes the eternal source of the Rosh Hashanah Shofar — celebrating living devotion and mercy."},
            {"x": 72, "y": 60, "icon": "⛰️", "label": "Summit of Wholehearted Trust", "detail": "Marks Abraham and Isaac's devotion answered by life, compassion, and blessing."},
        ],
        "visual_details": [
            "First amber dawn rays over Mount Moriah — the exact mountain where the Holy Temple in Jerusalem would later stand.",
            "Ram caught in the thicket — becomes the eternal source of the Rosh Hashanah Shofar.",
            "Quiet limestone summit — marks ultimate devotion (Mesirut Nefesh) answered by life and mercy.",
        ],
        "torah_meaning": "Every Rosh Hashanah we blow a ram's horn to recall Mount Moriah — reminding us that G-d desires living devotion and compassion, not human sacrifice.",
        "takeaway": "Wholehearted courage opens doors we could never see until we climb the mountain.",
    },
    "/art/rachel-well-haran.jpg": {
        "title": "The Well of Haran at Golden Hour — Living Waters",
        "verse_anchor": "Genesis 29:2–10",
        "hotspots": [
            {"x": 42, "y": 68, "icon": "🪨", "label": "Heavy Stone Over the Well", "detail": "Obstacles that look immovable to a whole crowd become light when purposeful love arrives."},
            {"x": 72, "y": 58, "icon": "🐑", "label": "Flocks at Golden Hour", "detail": "Mirrors the Torah's timeless image of living water nourishing a whole community."},
            {"x": 26, "y": 32, "icon": "🌴", "label": "Oasis Palms of Haran", "detail": "Shows how a single open well transforms barren desert ground into life."},
        ],
        "visual_details": [
            "Heavy stone resting over the well's mouth — represents obstacles that seem immovable until purposeful love arrives.",
            "Flocks gathering in warm golden light — mirrors the Torah's image of water as life-giving wisdom.",
            "Desert oasis trees — shows how a single well transforms barren ground into community.",
        ],
        "torah_meaning": "Midrash Rabbah teaches that when Jacob saw Rachel, he rolled away the stone single-handedly like removing a stopper from a bottle — illustrating how love and purpose multiply human strength.",
        "takeaway": "When you act for someone else's good, heavy stones become light enough to lift.",
    },
    "/art/jacobs-ladder.jpg": {
        "title": "Jacob's Ladder Between Earth & Heaven",
        "verse_anchor": "Genesis 28:12–17",
        "hotspots": [
            {"x": 50, "y": 74, "icon": "🪨", "label": "Planted Firmly on Earth", "detail": "Judaism's core blueprint: don't flee the physical world — elevate everyday life right where your feet stand."},
            {"x": 50, "y": 42, "icon": "✨", "label": "Angels Ascending & Descending", "detail": "Rashi notes angels ascend first: spiritual elevation starts with human choices down on earth."},
            {"x": 50, "y": 18, "icon": "🌌", "label": "Gateway to Heaven (Bethel)", "detail": "Jacob awoke and exclaimed: 'Surely G-d is in this place, and I did not know it!'"},
        ],
        "visual_details": [
            "Ladder firmly planted on rocky ground while its top touches heaven — Judaism's blueprint: don't escape earth, elevate it.",
            "Angels ascending first and then descending — Rashi explains the guardian angels of Eretz Yisrael escort Jacob upward while Diaspora angels descend to accompany him abroad.",
            "Humble stone pillow below — Midrash says twelve stones merged into one, symbolizing unity among the Twelve Tribes.",
        ],
        "torah_meaning": "Upon waking, Jacob declared: 'Surely G-d is in this place, and I did not know it!' — teaching that sacredness isn't only in palaces; any ordinary stone becomes Bethel ('House of G-d') when approached with awareness.",
        "takeaway": "Keep your feet firmly on earth and your mind anchored in heaven.",
    },
    "/art/jacob-camp-night.jpg": {
        "title": "Alone at the Jabbok Ford Beneath the Stars",
        "verse_anchor": "Genesis 32:23–25",
        "hotspots": [
            {"x": 46, "y": 68, "icon": "🌊", "label": "Midnight River Crossing", "detail": "The Jabbok ford where Jacob safely ferried his entire family across before facing the night alone."},
            {"x": 26, "y": 54, "icon": "🏮", "label": "Lone Camp Lantern", "detail": "Rashi (Chullin 91a) notes Jacob returned even for small earthen jars — honoring every honest resource."},
            {"x": 64, "y": 24, "icon": "🌌", "label": "Deep Starlit Watch", "detail": "Quiet inner composure beneath the stars right before life's defining spiritual breakthrough."},
        ],
        "visual_details": [
            "Quiet glowing river crossing at midnight — the Jabbok ford where Jacob ferried his family across to safety first.",
            "Lone camp lantern under deep night sky — Rashi (Chullin 91a) notes Jacob went back even for small earthen jars (Pachim Ketanim).",
            "Calm reflective water — symbolizes inner composure before an uncertain dawn.",
        ],
        "torah_meaning": "The Talmud marvels that righteous people care for even small possessions because every honest resource is a trust from G-d — and that quiet integrity prepared Jacob for his greatest spiritual breakthrough.",
        "takeaway": "Faithfulness in small, unseen details prepares us for life's defining moments.",
    },
    "/art/esau-riders-horizon.jpg": {
        "title": "Mount Seir Horizon — Preparing With Prayer, Diplomacy & Courage",
        "verse_anchor": "Genesis 32:4–9",
        "hotspots": [
            {"x": 68, "y": 48, "icon": "🐎", "label": "Riders on Mount Seir Ridge", "detail": "Looming crisis on the horizon — prompting Jacob's timeless three-part response."},
            {"x": 34, "y": 64, "icon": "🕊️", "label": "Wide Valley of Diplomacy", "detail": "Rashi explains Jacob's blueprint: Doron (peaceful gifts), Tefillah (prayer), and practical readiness."},
            {"x": 50, "y": 26, "icon": "☀️", "label": "Golden Dawn Dust", "detail": "Shows steady trust in Heaven paired with calm, responsible preparation."},
        ],
        "visual_details": [
            "Distant riders silhouetted along the ochre ridge — illustrates looming challenge on the horizon.",
            "Wide sunlit valley between camps — shows space for wisdom and preparation before conflict.",
            "Golden dust catching dawn light — evokes Jacob's three-part classical strategy.",
        ],
        "torah_meaning": "Rashi explains Jacob's timeless three-step response to crisis: Doron (peaceful diplomacy/gifts), Tefillah (humble prayer), and Milchamah (practical readiness) — trusting G-d while acting responsibly.",
        "takeaway": "Meet every challenge with an open hand of peace, a humble prayer, and steady preparation.",
    },
    "/art/jacob-gifts-caravan.jpg": {
        "title": "The Caravan of Peace Gifts Crossing Gilead",
        "verse_anchor": "Genesis 32:14–21",
        "hotspots": [
            {"x": 32, "y": 62, "icon": "🐪", "label": "Spaced Waves of Gifts", "detail": "Rashi notes Jacob left open space between each drove so generosity would soften anger step by step."},
            {"x": 64, "y": 54, "icon": "🛤️", "label": "Hillside Road Through Gilead", "detail": "Patient gestures of respect bridging twenty years of estrangement."},
            {"x": 48, "y": 26, "icon": "🌇", "label": "Warm Peacemaking Glow", "detail": "Proves humility and generosity can melt walls that anger only builds higher."},
        ],
        "visual_details": [
            "Successive waves of flocks separated by open space — Jacob spaced each gift out so generosity would soften anger step by step.",
            "Winding hillside path through Gilead — bridges estrangement across generations.",
            "Warm golden afternoon glow — reflects humble peacemaking in action.",
        ],
        "torah_meaning": "Rashi notes Jacob's wisdom in leaving space between each drove: patient, repeated gestures of respect accomplish what a single hurried speech cannot.",
        "takeaway": "Patience and generosity can melt walls that anger only builds higher.",
    },
    "/art/jacob-angel-dawn.jpg": {
        "title": "Peniel — Wrestling Until Dawn & Becoming Israel",
        "verse_anchor": "Genesis 32:25–32",
        "hotspots": [
            {"x": 54, "y": 24, "icon": "🌅", "label": "Healing Sunrise at Peniel", "detail": "'The sun rose upon him' (Gen 32:32) — Rashi teaches the morning sun shone to heal Jacob's limp."},
            {"x": 30, "y": 58, "icon": "🔥", "label": "Struggle Yielding a Blessing", "detail": "'I will not let you go unless you bless me' — earning the eternal name Yisrael."},
            {"x": 72, "y": 66, "icon": "🪨", "label": "Steady Footing on Rocky Shore", "detail": "Honest struggle doesn't weaken faith; it reveals who we truly are."},
        ],
        "visual_details": [
            "First golden sunbeams breaking over the Jabbok valley — the Torah says 'The sun rose upon him' to heal his limp.",
            "Mist parting from night into morning — symbolizes emerging from struggle with a deeper identity.",
            "Steady footing on rocky shore — reflects refusing to let go of a hardship until it yields a blessing.",
        ],
        "torah_meaning": "Jacob receives the name Yisrael ('one who wrestled with the divine and human and prevailed') — proving that honest struggle doesn't weaken faith; it reveals who we truly are.",
        "takeaway": "Never walk away from a hard night without asking what blessing it came to teach you.",
    },
    "/art/jacob-esau-reunion.jpg": {
        "title": "Reconciliation on the Hills of Gilead",
        "verse_anchor": "Genesis 33:4",
        "hotspots": [
            {"x": 50, "y": 54, "icon": "🤝", "label": "Reunion After Twenty Years", "detail": "Special dots (Nekudot) sit above 'and he kissed him' in the Torah scroll — Rabbi Shimon says Esau's compassion truly awoke."},
            {"x": 52, "y": 24, "icon": "☀️", "label": "Open Sunlight Above Both Camps", "detail": "Jacob's healing words: 'Seeing your face is like seeing the face of G-d.'"},
            {"x": 26, "y": 68, "icon": "🕊️", "label": "Green Hills of Gilead", "detail": "Honors choosing dignity, humility, and reconciliation over old bitterness."},
        ],
        "visual_details": [
            "Two long-estranged brothers meeting in open sunlight on the green hills of Gilead — replaces decades of tension with an embrace.",
            "Open sky above both camps — echoes Jacob's remarkable words: 'Seeing your face is like seeing the face of G-d.'",
            "Peaceful landscape — honors the dignity of choosing reconciliation over revenge.",
        ],
        "torah_meaning": "In the Torah scroll, special dots (Nekudot) appear above the word 'Vayishakeihu' (and he kissed him) — Rashi shares both views, including Rabbi Shimon bar Yochai's view that in that genuine moment Esau's compassion truly awoke.",
        "takeaway": "When we approach another person seeing the Divine spark within them, old resentments can heal.",
    },
    "/art/bethel-altar-stones.jpg": {
        "title": "The Anointed Stone Pillar of Bethel Beneath the Oak",
        "verse_anchor": "Genesis 35:1–15",
        "hotspots": [
            {"x": 46, "y": 64, "icon": "🪨", "label": "Anointed Pillar (Matzevah)", "detail": "Jacob returned to Bethel to fulfill the exact vow he made twenty years earlier when fleeing empty-handed."},
            {"x": 74, "y": 38, "icon": "🌳", "label": "Sheltering Ancient Oak", "detail": "Anchors living memory, covenant, and gratitude across generations."},
            {"x": 32, "y": 24, "icon": "☀️", "label": "Golden Rays of Confirmation", "detail": "Marks G-d confirming the eternal name Israel anew upon Jacob."},
        ],
        "visual_details": [
            "Stacked limestone altar & standing pillar (Matzevah) — Jacob fulfilled the vow he made twenty years earlier when fleeing empty-handed.",
            "Ancient sheltering oak tree — anchors memory and gratitude across generations.",
            "Soft golden rays descending onto stone — marks G-d confirming the name Israel anew.",
        ],
        "torah_meaning": "Keeping a promise made in hard times once prosperity arrives is one of Torah's highest measures of character — returning to Bethel closes the circle in gratitude.",
        "takeaway": "Remember in bright days the promises and gratitude you felt in the dark.",
    },
    "/art/rachel-road-bethlehem.jpg": {
        "title": "The Quiet Road to Bethlehem — Kever Rachel",
        "verse_anchor": "Genesis 35:19–20",
        "hotspots": [
            {"x": 46, "y": 58, "icon": "🪨", "label": "Roadside Pillar of Rachel", "detail": "Buried right beside the highway so Mama Rachel could pray for her children walking past into exile."},
            {"x": 26, "y": 66, "icon": "🌿", "label": "Cypress & Olive Path", "detail": "Symbolizes a mother's love waiting faithfully along the road of Jewish history."},
            {"x": 70, "y": 28, "icon": "🌇", "label": "Promise of Return", "detail": "Jeremiah 31:16: 'Refrain your voice from weeping... your children shall return to their border.'"},
        ],
        "visual_details": [
            "Lonely stone roadside memorial at warm twilight — Rachel was buried right along the public highway rather than in the distant Cave of Machpelah.",
            "Gentle cypresses & olive path — symbolizes a mother waiting beside the road of Jewish history.",
            "Soft violet-gold horizon — evokes comfort, mercy, and enduring hope.",
        ],
        "torah_meaning": "Rashi explains why Jacob buried Rachel on the road to Bethlehem: centuries later, when her children walked past into exile, Mama Rachel would weep and pray for them until G-d answered (Jeremiah 31:16): 'Your children shall return to their border.'",
        "takeaway": "True love places itself right along the road where others walk, ready to comfort them.",
    },
    "/art/burning-bush.jpg": {
        "title": "The Burning Bush at Mount Horeb — Fire That Never Consumes",
        "verse_anchor": "Exodus 3:2–5",
        "hotspots": [
            {"x": 50, "y": 58, "icon": "🔥", "label": "Blazing Yet Unconsumed", "detail": "Rashi asks why G-d chose a lowly thornbush: 'I am with them in their distress' — enduring every fire."},
            {"x": 28, "y": 66, "icon": "👁️", "label": "Turning Aside to Notice", "detail": "Moses earned leadership the moment he paused his busy flock and turned aside to look closely."},
            {"x": 70, "y": 28, "icon": "⛰️", "label": "Quiet Slopes of Mount Horeb", "detail": "No corner of the desert is too humble for G-d's presence to shine."},
        ],
        "visual_details": [
            "Humble desert thornbush glowing with radiant fire yet remaining green and whole — teaches that Divine presence rests in humility, not arrogance.",
            "Quiet desert mountainside — Moses noticed the wonder only because he paused and 'turned aside to see.'",
            "Warm sacred light — symbolizes the eternal resilience of the Jewish people through every fire.",
        ],
        "torah_meaning": "Rashi asks why G-d appeared inside a lowly thornbush instead of a towering cedar: to say 'I am with them in their distress' — no place is too humble for G-d's presence.",
        "takeaway": "Slow down enough to notice the quiet miracles burning right beside your daily path.",
    },
    "/art/exodus-sea.jpg": {
        "title": "Splitting the Sea of Reeds — Courage Before the Miracle",
        "verse_anchor": "Exodus 14:21–22",
        "hotspots": [
            {"x": 24, "y": 54, "icon": "🌊", "label": "Towering Walls of Turquoise", "detail": "Nature itself yields to freedom — standing like crystal walls on right and left."},
            {"x": 50, "y": 68, "icon": "👣", "label": "Nachshon's First Step", "detail": "Talmud Sotah 37a teaches the sea split ONLY after Nachshon walked bravely into the waves."},
            {"x": 50, "y": 22, "icon": "☀️", "label": "Pillar of Light Guiding Forward", "detail": "Divine protection illuminating the dry path straight through impossible depths."},
        ],
        "visual_details": [
            "Towering walls of luminous turquoise water opening a dry path — reveals nature itself yielding to freedom and redemption.",
            "Shaft of golden light guiding forward — recalls the Pillar of Cloud and Pillar of Fire.",
            "Calm pathway through the depths — echoes Nachshon ben Aminadav stepping into the waves before they parted.",
        ],
        "torah_meaning": "The Talmud (Sotah 37a) teaches that the sea did not split while Israel stood debating on the shore — it split the moment Nachshon walked forward in trust.",
        "takeaway": "Take the first courageous step of faith, and the waters ahead will make a way.",
    },
    "/art/passover-seder-table.jpg": {
        "title": "The Illuminated Passover Seder Table — Four Cups & Matzah",
        "verse_anchor": "Exodus 13:8 · Pesachim 116b",
        "hotspots": [
            {"x": 48, "y": 64, "icon": "🍽️", "label": "Six-Symbol Seder Plate", "detail": "Turns the entire dinner table into an interactive classroom designed to spark children's questions."},
            {"x": 28, "y": 54, "icon": "🍷", "label": "Four Cups of Redemption", "detail": "Honors the four Divine promises of freedom in Exodus 6:6–7."},
            {"x": 74, "y": 52, "icon": "🫓", "label": "Three Hand-Baked Matzot", "detail": "The bread of humility and swift liberation — reminding each generation to see itself leaving Egypt."},
        ],
        "visual_details": [
            "Silver Seder plate with six symbolic foods (Maror, Charoset, Karpas, Zeroa, Beitzah, Chazeret) — turns the entire dinner table into an interactive classroom for children.",
            "Three Matzot & Four Cups of Wine — represent the four expressions of Redemption and the haste of freedom.",
            "Warm candlelight — fulfills 'In every generation, each person must see themselves as though they personally left Egypt.'",
        ],
        "torah_meaning": "Passover places the youngest child's questions (Mah Nishtanah) at the center of the night — proving that Jewish continuity thrives on curiosity, story, and warmth.",
        "takeaway": "Freedom begins when we ask honest questions and pass our story to the next generation.",
    },
    "/art/sinai-tablets.jpg": {
        "title": "Mount Sinai — The Two Tablets of the Covenant",
        "verse_anchor": "Exodus 20:1–14",
        "hotspots": [
            {"x": 38, "y": 56, "icon": "🪨", "label": "First Five: Between Us & G-d", "detail": "Anchored in faith, Shabbat, and honoring parents — paired side-by-side with human ethics."},
            {"x": 62, "y": 56, "icon": "⚖️", "label": "Second Five: Between People", "detail": "Mechilta notes 'I am G-d' faces 'Do not murder' — honoring Heaven means honoring every human soul."},
            {"x": 50, "y": 22, "icon": "⚡", "label": "Voice Echoing in 70 Languages", "detail": "Midrash teaches Sinai's truth radiated outward for all humanity to hear."},
        ],
        "visual_details": [
            "Two matching stone tablets — the first five commandments govern our relationship with G-d; the second five govern how we treat every human being.",
            "Golden lightning breaking through Sinai clouds — reflects the Midrash that Sinai's voice echoed in all 70 languages.",
            "Parallel engraved structure — shows that honoring G-d and honoring people are inseparable halves of one covenant.",
        ],
        "torah_meaning": "The Mechilta points out that Tablet 1 ('I am G-d') stands directly opposite Tablet 2 ('Do not murder'): harming a human being diminishes the Divine image stamped upon every soul.",
        "takeaway": "Love of Heaven is proven by how gently and honestly we treat the person standing next to us.",
    },
    "/art/mishkan-tabernacle.jpg": {
        "title": "The Mishkan — Building a Sanctuary in the Wilderness",
        "verse_anchor": "Exodus 25:8",
        "hotspots": [
            {"x": 46, "y": 56, "icon": "⛺", "label": "Tapestries of Generous Hearts", "detail": "Every woven blue, purple, and crimson thread came from voluntary Nedivat Lev donations."},
            {"x": 70, "y": 64, "icon": "🕎", "label": "Golden Vessels of Light", "detail": "Unites daily practical service with spiritual illumination inside the camp."},
            {"x": 32, "y": 24, "icon": "🌌", "label": "'I Will Dwell Within Them'", "detail": "The Sages note Exodus 25:8 says 'within THEM' — every open heart becomes a portable Sanctuary."},
        ],
        "visual_details": [
            "Woven blue, purple & crimson tapestries framing golden vessels — every color and timber came from voluntary generous hearts (Nedivat Lev).",
            "Golden Menorah & Altar courtyard — symbolizes spiritual light paired with daily service.",
            "Portable sanctuary under desert skies — teaches that G-d travels with us wherever life leads.",
        ],
        "torah_meaning": "The Torah says 'Make Me a sanctuary, and I will dwell *within them*' — not merely inside the building, note the sages, but inside every single heart that welcomes holiness.",
        "takeaway": "Every home and heart becomes a Mishkan when filled with kindness, study, and prayer.",
    },
    "/art/sukkot-arba-minim.jpg": {
        "title": "Sukkot — The Four Species (Arba Minim) & Joyful Unity",
        "verse_anchor": "Leviticus 23:40",
        "hotspots": [
            {"x": 36, "y": 64, "icon": "🍋", "label": "Golden Etrog (Taste & Scent)", "detail": "Represents Torah learning paired with good deeds — held right beside all three other species."},
            {"x": 64, "y": 52, "icon": "🌿", "label": "Lulav, Myrtle & Willow Bound", "detail": "Midrash Rabbah teaches the mitzvah is ONLY complete when all four types of people stand together as one."},
            {"x": 50, "y": 22, "icon": "✨", "label": "Leafy Schach Under Open Sky", "detail": "Reminds us that true shelter comes from trust in Heaven, not thick concrete walls."},
        ],
        "visual_details": [
            "Golden Etrog (taste & fragrance), Lulav palm (taste), Hadas myrtle (fragrance), and Aravah willow — four completely different plants bound together in one hand.",
            "Sunlit leafy Sukkah shade (Schach) — reminds us that true security comes from G-d's shelter, not thick roofs.",
            "Vibrant autumn harvest hues — celebrates Zeman Simchateinu, the Season of Our Joy.",
        ],
        "torah_meaning": "Midrash Rabbah explains that the Four Species represent four types of people in every community — and the mitzvah is ONLY fulfilled when all four are held tightly together as one!",
        "takeaway": "A community is only complete when every single person — different as they may be — is embraced together.",
    },
    "/art/shabbat-table-candles.jpg": {
        "title": "Shabbat Sanctuary Table — Crown of the Week",
        "verse_anchor": "Genesis 2:1–3",
        "hotspots": [
            {"x": 32, "y": 40, "icon": "🕯️", "label": "Twin Shabbat Candles", "detail": "Golden warmth across white linen welcoming Shabbat Kallah — peace and presence in the home."},
            {"x": 62, "y": 66, "icon": "🍞", "label": "Braided Challah & Kiddush", "detail": "Transforms an ordinary Friday meal into a spiritual sanctuary of gratitude."},
            {"x": 76, "y": 32, "icon": "✨", "label": "Unhurried Evening Glow", "detail": "Invites screens off, conversation open, and souls restored for one sacred day."},
        ],
        "visual_details": [
            "Radiant twin candles casting golden warmth across white linen — welcomes Shabbat Kallah (the Shabbat Bride).",
            "Braided challah & kiddush cup — transforms physical nourishment into spiritual celebration.",
            "Quiet evening glow — invites screens off, conversation on, and hearts unhurried.",
        ],
        "torah_meaning": "Ahad Ha'am famously wrote: 'More than the Jewish people have kept Shabbat, Shabbat has kept the Jewish people' — a weekly sanctuary in time that restores family and soul.",
        "takeaway": "Give your soul one unhurried day to simply rejoice in what already is.",
    },
    "/art/chanukah-menorah.jpg": {
        "title": "The Golden Menorah — One Pure Cruse of Olive Oil",
        "verse_anchor": "Talmud Shabbat 21b",
        "hotspots": [
            {"x": 50, "y": 34, "icon": "🔥", "label": "Steady Ascending Flames", "detail": "Recalls the single sealed cruse of pure olive oil that burned eight miraculous days in the Temple."},
            {"x": 28, "y": 54, "icon": "🕎", "label": "Hammered Golden Branches", "detail": "Symbolizes unwavering spiritual integrity shining brightly through every era of darkness."},
            {"x": 74, "y": 60, "icon": "✨", "label": "The Pintele Yid Spark", "detail": "Chassidus teaches that one untouched drop of pure faith inside every soul can never be extinguished."},
        ],
        "visual_details": [
            "Gleaming golden branches lit with steady flames — recalls the single sealed cruse of pure olive oil that burned eight miraculous days.",
            "Warm chiaroscuro contrast — symbolizes spiritual integrity triumphing over pressure to assimilate.",
            "Ascending light — each evening shines brighter than the night before.",
        ],
        "torah_meaning": "Chassidus explains that the sealed cruse of oil represents the Pintele Yid — the untouched core of pure faith inside every soul that can never be extinguished.",
        "takeaway": "Even one small drop of pure sincerity can burn far longer than anyone expects.",
    },
    "/art/jonah-sea.jpg": {
        "title": "Jonah & the Stormy Sea — Teshuvah Knows No Border",
        "verse_anchor": "Jonah 1:4–15 · Yom Kippur Minchah",
        "hotspots": [
            {"x": 46, "y": 60, "icon": "⛵", "label": "Vessel Riding Storm Swells", "detail": "Reminds us we can never sail away from our calling or from G-d's compassionate care."},
            {"x": 52, "y": 24, "icon": "☀️", "label": "Mercy Piercing Storm Clouds", "detail": "Read at the climax of Yom Kippur to declare that G-d's mercy reaches even distant Nineveh."},
            {"x": 76, "y": 68, "icon": "🌊", "label": "Gates of Return Always Open", "detail": "Honest Teshuvah can turn any storm around and rewrite destiny."},
        ],
        "visual_details": [
            "Dramatic wooden vessel riding cobalt swells beneath breaking golden clouds — reminds us we can never sail away from our calling.",
            "Shaft of light piercing storm waves — symbolizes G-d's mercy reaching even Nineveh.",
            "Vast ocean horizon — read every Yom Kippur afternoon to proclaim that Teshuvah (return) is always open.",
        ],
        "torah_meaning": "We read the Book of Jonah at the climax of Yom Kippur because it proves two unshakable truths: no one is beyond G-d's care, and honest repentance always transforms destiny.",
        "takeaway": "It is never too late to turn around, answer your calling, and begin again.",
    },
    "/art/promised-land.jpg": {
        "title": "Eretz Yisrael — Land of Milk, Honey & Promise",
        "verse_anchor": "Deuteronomy 8:7–10",
        "hotspots": [
            {"x": 28, "y": 54, "icon": "🌄", "label": "Sunlit Judean Hills", "detail": "Evokes Moses gazing across the Jordan from Mount Nebo toward the Land of Promise."},
            {"x": 58, "y": 66, "icon": "🌿", "label": "Orchards & Living Waters", "detail": "Fulfills the Torah's blessing of the Seven Species — wheat, barley, vines, figs, pomegranates, olives & dates."},
            {"x": 74, "y": 26, "icon": "☀️", "label": "Eyes of Heaven Upon the Land", "detail": "Deuteronomy 11:12: 'A land that the eyes of G-d watch over from year's start to year's end.'"},
        ],
        "visual_details": [
            "Sweeping hills, valleys, and sunlit golden orchards — evokes Moses gazing across the Jordan from Mount Nebo.",
            "Flowing waters & terraced land — fulfills the Torah's blessing of the Seven Species.",
            "Wide luminous sky — embodies the eternal bond between the Jewish people and the Land of Israel.",
        ],
        "torah_meaning": "The Torah describes Israel as 'a land that the eyes of G-d are continuously upon, from the beginning of the year until the end of the year' (Deut. 11:12).",
        "takeaway": "Gratitude turns every blessing of land and livelihood into a song of thanks.",
    },
    "/art/jerusalem-scroll.jpg": {
        "title": "Sefer Torah & Eternal Jerusalem — Tree of Life",
        "verse_anchor": "Proverbs 3:18 · Isaiah 2:3",
        "hotspots": [
            {"x": 42, "y": 62, "icon": "📜", "label": "Unrolled Kosher Parchment", "detail": "'It is a Tree of Life to those who hold fast to it' — every single letter is indispensable."},
            {"x": 72, "y": 36, "icon": "🏛️", "label": "Golden Jerusalem Silhouette", "detail": "Echoes Isaiah 2:3: 'From Zion shall go forth Torah, and the word of G-d from Jerusalem.'"},
            {"x": 26, "y": 42, "icon": "🕯️", "label": "Unbroken Chain From Sinai", "detail": "Every balanced column preserves the exact sacred text transmitted across 3,300 years."},
        ],
        "visual_details": [
            "Unrolled kosher parchment scroll illuminated by warm lamp light — 'It is a Tree of Life to those who hold fast to it.'",
            "Golden Jerusalem stone silhouette in the distance — recalls 'From Zion shall go forth Torah.'",
            "Carefully balanced columns — symbolizes unbroken transmission from Sinai to today.",
        ],
        "torah_meaning": "Every letter in a Sefer Torah is essential — if even one single letter is missing, the entire scroll is incomplete, just like every single Jew in the community.",
        "takeaway": "You are an irreplaceable letter in the living scroll of your community.",
    },
    "/art/ruth-harvest.jpg": {
        "title": "Ruth in the Barley Fields of Bethlehem — Quiet Chessed",
        "verse_anchor": "Ruth 2:2–12 · Shavuot",
        "hotspots": [
            {"x": 32, "y": 66, "icon": "🌾", "label": "Gleaning Sheaves (Leket & Pe'ah)", "detail": "The Torah's built-in dignity for the needy — leaving harvest corners so everyone eats with honor."},
            {"x": 68, "y": 42, "icon": "🏘️", "label": "Hills of Bethlehem", "detail": "Through Ruth's quiet, unselfish loyalty (Chessed) arose the royal dynasty of King David."},
            {"x": 50, "y": 24, "icon": "🌇", "label": "Golden-Hour Warmth", "detail": "Midrash notes the Book of Ruth was written simply to show how vast is the reward of kindness."},
        ],
        "visual_details": [
            "Golden sunlit barley harvest fields — illustrates the Torah's social safety net (Leket, Shichechah & Pe'ah — leaving sheaves for the needy).",
            "Distant limestone village of Bethlehem — birthplace of King David's dynasty through Ruth's loyalty.",
            "Warm golden-hour glow — embodies unselfish loving-kindness (Chessed).",
        ],
        "torah_meaning": "The Midrash notes that the Book of Ruth contains no laws of purity or impurity — it was written solely to teach how vast is the reward of simple, loyal kindness.",
        "takeaway": "Ordinary acts of quiet loyalty and kindness build legacies that last forever.",
    },
    "/art/david-harp.jpg": {
        "title": "King David's Harp (Kinnor) — The Midnight Song of Psalms",
        "verse_anchor": "Psalm 57:9 · Berachot 3b",
        "hotspots": [
            {"x": 42, "y": 58, "icon": "🎵", "label": "David's Midnight Harp", "detail": "Talmud Berachot 3b tells how the north wind brushed David's strings at midnight to wake him for Torah."},
            {"x": 68, "y": 30, "icon": "🌌", "label": "Starlit Jerusalem Terrace", "detail": "Where King David turned both tears and triumph into the 150 timeless Psalms (Tehillim)."},
            {"x": 24, "y": 68, "icon": "🕯️", "label": "Candlelight of Honest Prayer", "detail": "Invites every generation to pour joy, fear, and gratitude honestly before Heaven."},
        ],
        "visual_details": [
            "Carved wooden harp catching gentle night breeze — Talmud Berachot 3b describes the north wind playing across David's harp at midnight to wake him for Torah study.",
            "Starlit Jerusalem terrace — transforms both tears and triumph into eternal poetry (Tehillim).",
            "Warm amber candlelight — invites heartfelt prayer in every mood of life.",
        ],
        "torah_meaning": "King David poured every human emotion — joy, fear, gratitude, longing — into the 150 Psalms so every generation would have honest words for speaking to G-d.",
        "takeaway": "Let your heart's honest song — whether joyful or aching — become your prayer.",
    },
    "/art/solomon-temple.jpg": {
        "title": "The Beit HaMikdash — House of Prayer for All Nations",
        "verse_anchor": "1 Kings 8:27–43 · Isaiah 56:7",
        "hotspots": [
            {"x": 46, "y": 54, "icon": "🏛️", "label": "Stones Dressed in Peace", "detail": "Built without iron weapons striking stone — reminding us that holiness is constructed through harmony, not force."},
            {"x": 28, "y": 72, "icon": "🕊️", "label": "Broad Welcoming Steps", "detail": "King Solomon prayed that even the traveler from a distant land be welcomed and answered here."},
            {"x": 72, "y": 28, "icon": "🌅", "label": "Dawn Over Mount Moriah", "detail": "Talmud Shabbat 119b teaches the world stands on the Torah voices of children and acts of Ahavat Chinam."},
        ],
        "visual_details": [
            "Monumental sunlit Jerusalem limestone courts and golden sanctuary gates — built in peace without iron weapons striking stone.",
            "Broad welcoming steps — recalls King Solomon's prayer that even the stranger from a distant land be answered here.",
            "Radiant dawn sky — symbolizes universal peace and spiritual harmony.",
        ],
        "torah_meaning": "The Talmud (Shabbat 119b) teaches that Jerusalem's enduring foundation is the Torah voices of schoolchildren and acts of mutual love (Ahavat Chinam).",
        "takeaway": "Every act of groundless love rebuilds a stone of the sanctuary.",
    },
    "/art/elijah-horeb.jpg": {
        "title": "Elijah at Mount Horeb — The Still Small Voice",
        "verse_anchor": "1 Kings 19:11–13",
        "hotspots": [
            {"x": 50, "y": 32, "icon": "✨", "label": "Kol Demamah Dakah (Whisper)", "detail": "G-d was not in the hurricane, earthquake, or fire — but in the quiet, still small voice."},
            {"x": 28, "y": 62, "icon": "⛰️", "label": "Mountain Cave of Horeb", "detail": "On the very mountain of Sinai, Elijah discovered that truth whispers louder than noise."},
            {"x": 72, "y": 66, "icon": "🕊️", "label": "Serene Desert Stillness", "detail": "Invites us to step back from distraction so we can hear inner clarity."},
        ],
        "visual_details": [
            "Quiet mountain cave overlooking dramatic wind-swept cliffs — shows G-d was not in the hurricane, earthquake, or fire.",
            "Soft gentle beam of still morning light — illustrates Kol Demamah Dakah, the 'still, small voice.'",
            "Serene desert stillness — reminds us that truth whispers louder than noise.",
        ],
        "torah_meaning": "Elijah learned on the very mountain of Sinai that G-d's deepest presence is heard not in spectacle or shouting, but in quiet, attentive stillness.",
        "takeaway": "Step back from the noise — the clearest wisdom almost always arrives in a whisper.",
    },
    "/art/esther-shushan.jpg": {
        "title": "Scroll of Esther in Shushan — Hidden Miracles (Venahafoch Hu)",
        "verse_anchor": "Esther 4:14 · Purim",
        "hotspots": [
            {"x": 34, "y": 44, "icon": "🏛️", "label": "Persian Marble Arches", "detail": "G-d's Name never once appears in Megillat Esther — yet His hidden hand guides every coincidence."},
            {"x": 66, "y": 54, "icon": "🏮", "label": "Courtyard Lantern of Courage", "detail": "Mordechai's call: 'Who knows if it was for this very moment you reached the palace?'"},
            {"x": 48, "y": 72, "icon": "👑", "label": "Venahafoch Hu (Turning to Joy)", "detail": "When a community stands united in courage and generosity, sorrow flips into celebration."},
        ],
        "visual_details": [
            "Ornate Persian marble arches bathed in golden evening light — reflects a world where G-d's Name is never once written explicitly, yet His hand guides every coincidence.",
            "Luminous courtyard lantern — recalls Mordechai's words: 'Who knows if it was for this very moment you reached royalty?'",
            "Warm royal tapestry tones — celebrates courage, unity, and turning sorrow into joy.",
        ],
        "torah_meaning": "Purim reveals that 'natural coincidences' are simply miracles wearing everyday clothes — and when Jews stand united in courage and generosity (Mishloach Manot & Matanot LaEvyonim), fate flips for good.",
        "takeaway": "Never underestimate why you were placed exactly where you are right now.",
    },
    "/art/sacred-symbols.jpg": {
        "title": "Sacred Emblems of Jewish Life — Menorah, Star & Scroll",
        "verse_anchor": "Exodus 25:31 · Proverbs 6:23",
        "hotspots": [
            {"x": 26, "y": 54, "icon": "🕎", "label": "Seven-Branched Menorah", "detail": "Wisdom and warmth radiating outward from the Sanctuary into the wider world."},
            {"x": 52, "y": 32, "icon": "✡️", "label": "Star of David (Magen David)", "detail": "Two interlocking triangles uniting heaven reaching down and earthly deeds rising up."},
            {"x": 74, "y": 62, "icon": "📜", "label": "Torah Scroll & Flame", "detail": "Proverbs 6:23: 'For a mitzvah is a candle, and Torah is living light.'"},
        ],
        "visual_details": [
            "Seven-branched Menorah — light of wisdom radiating outward to the world.",
            "Star of David (Magen David) — two interlocking triangles joining heaven reaching down and earth reaching up.",
            "Torah scroll & golden flame — 'For a mitzvah is a candle, and Torah is light.'",
        ],
        "torah_meaning": "Every Jewish symbol is not mere ornament — it is a visual reminder of our covenant to carry light, justice, and warmth into everyday life.",
        "takeaway": "Carry your heritage openly with warmth, dignity, and light.",
    },
    "/art/shechem-valley-gates.jpg": {
        "title": "The Gates of Ancient Shechem Between Gerizim & Ebal",
        "verse_anchor": "Genesis 33:18 · Deuteronomy 27",
        "hotspots": [
            {"x": 50, "y": 54, "icon": "🏛️", "label": "Walled City Between Twin Peaks", "detail": "Mount Gerizim (Blessing) and Mount Ebal (Accountability) — standing at life's moral crossroads."},
            {"x": 28, "y": 68, "icon": "🛤️", "label": "Open Gate of Wholeness", "detail": "Recalls Jacob arriving 'Shalem' — whole in body, spirit, and Torah."},
            {"x": 74, "y": 38, "icon": "🫒", "label": "Terraced Olive Slopes", "detail": "Mutual responsibility ('Kol Yisrael Areivim Zeh BaZeh') echoing across the valley."},
        ],
        "visual_details": [
            "Walled stone city nestled between twin mountains — Mount Gerizim (Mountain of Blessing) and Mount Ebal (Mountain of Accountability).",
            "Caravan road entering the open gate — recalls Jacob arriving 'Shalem' (whole in body, wealth, and Torah).",
            "Olive terraces climbing the slopes — reflects rooted life in the Land of Israel.",
        ],
        "torah_meaning": "Between the twin peaks of Gerizim and Ebal, Israel stood to affirm mutual responsibility ('Kol Yisrael Areivim Zeh BaZeh') — reminding us that every choice echoes across the community.",
        "takeaway": "Stand at life's crossroads with wholeness of heart and choose the path of blessing.",
    },
    "/art/hebron-oaks-mamre.jpg": {
        "title": "The Oaks of Mamre in Hebron — Home of the Patriarchs",
        "verse_anchor": "Genesis 18:1 · Genesis 35:27",
        "hotspots": [
            {"x": 38, "y": 46, "icon": "🌳", "label": "Ancient Oaks of Mamre", "detail": "Where Abraham ran despite pain to welcome three dusty strangers — Talmud Shabbat 127a calls hospitality supreme."},
            {"x": 70, "y": 58, "icon": "⛺", "label": "Open Tent of Welcome", "detail": "Open on all four sides so no traveler ever had to walk around to find a warm meal."},
            {"x": 54, "y": 24, "icon": "☀️", "label": "Sunlight Over Hebron Hills", "detail": "Where Jacob finally returned home to his father Isaac in lasting peace."},
        ],
        "visual_details": [
            "Ancient gnarled oak trees shading a welcoming desert tent — where Abraham ran despite pain to welcome three dusty travelers.",
            "Terraced hills of Hebron — where Jacob finally reunited with his father Isaac in peace.",
            "Golden sunlight filtering through leaves — symbolizes hospitality that invites the Divine presence.",
        ],
        "torah_meaning": "The Talmud (Shabbat 127a) learns from Abraham under the Oaks of Mamre that welcoming guests is even greater than greeting the Divine Presence itself.",
        "takeaway": "An open door and a warm table are among the holiest mitzvot on earth.",
    },
    "/art/jordan-valley-dawn.jpg": {
        "title": "Dawn Over the Jordan Valley & Hills of Gilead",
        "verse_anchor": "Joshua 3:14–17",
        "hotspots": [
            {"x": 46, "y": 64, "icon": "🌊", "label": "Winding Jordan Waters", "detail": "The threshold between forty years of desert wandering and building permanent homes and communities."},
            {"x": 26, "y": 52, "icon": "🌿", "label": "Green Tamarisk Banks", "detail": "Shows how life flourishes wherever living water of Torah and kindness flows."},
            {"x": 70, "y": 26, "icon": "🌅", "label": "Modeh Ani Golden Dawn", "detail": "Echoes each morning's fresh gratitude for bringing yesterday's inspiration into today's craft."},
        ],
        "visual_details": [
            "Silver morning mist rising above winding river waters — marks the threshold between wilderness wandering and purposeful building.",
            "Green tamarisk banks — shows life flourishing wherever living water flows.",
            "Golden sunrise — echoes the renewal of each morning's Modeh Ani gratitude.",
        ],
        "torah_meaning": "Crossing the Jordan transformed a nomadic generation into builders of homes, vineyards, and communities — turning faith from desert miracle into daily craft.",
        "takeaway": "Bring yesterday's inspiration across the river into today's practical life.",
    },
    "/art/canaan-olive-groves.jpg": {
        "title": "Olive Groves & Pomegranates of Judea",
        "verse_anchor": "Deuteronomy 8:8 · Song of Songs 4:3",
        "hotspots": [
            {"x": 32, "y": 54, "icon": "🫒", "label": "Ancient Olive Trees", "detail": "Talmud Menachot 53b compares Israel to the olive: pure oil emerges under pressure and always rises to the top."},
            {"x": 66, "y": 66, "icon": "🍎", "label": "Ruby Pomegranates", "detail": "Mirroring the 613 mitzvot — even the quietest person is filled with hidden sweetness and merit."},
            {"x": 54, "y": 28, "icon": "🏔️", "label": "Judean Stone Terraces", "detail": "Hand-built across generations — proof that patient stewardship endures for centuries."},
        ],
        "visual_details": [
            "Ancient olive trees — Rashi & Talmud Menachot 53b compare Israel to the olive: just as pure oil emerges only when pressed, inner brilliance shines under challenge.",
            "Ruby pomegranates — traditionally said to mirror the 613 mitzvot filled with sweetness.",
            "Warm limestone terraces — reflects patience across generations.",
        ],
        "torah_meaning": "Just as olive oil never mixes away into other liquids and always rises to the top, timeless Torah values preserve their clarity in every era.",
        "takeaway": "Even the quietest person is as full of merit as a pomegranate is full of seeds.",
    },
    "/art/samson-wheat-fields.jpg": {
        "title": "Golden Wheat Fields & Vineyards of Judea",
        "verse_anchor": "Judges 15 · Psalm 126:5",
        "hotspots": [
            {"x": 30, "y": 64, "icon": "🌾", "label": "Ripening Golden Wheat", "detail": "Psalm 126:5: 'Those who sow in tears shall reap in joy' — patience always yields its harvest."},
            {"x": 66, "y": 58, "icon": "🧱", "label": "Stone Vineyard Walls", "detail": "Healthy boundaries protect growth — Pirkei Avot 4:1 teaches true might is mastering oneself."},
            {"x": 52, "y": 24, "icon": "🌇", "label": "Amber Judean Horizon", "detail": "Evokes the sunlit foothills of Judea where courage and stewardship meet."},
        ],
        "visual_details": [
            "Ripening golden wheat swaying under amber clouds — recalls 'Those who sow in tears shall reap in joy.'",
            "Stone vineyard walls — symbolizes careful stewardship and boundaries that protect growth.",
            "Dramatic sunlit hills — evokes the heroic era of the Judges.",
        ],
        "torah_meaning": "The sages teach that physical strength alone fades quickly — true might ('Eizehu Gibor?') belongs to the person who masters their own impulses (Pirkei Avot 4:1).",
        "takeaway": "Sow patience and goodness today; the harvest always arrives in its season.",
    },
    "/art/psalms-harp-jerusalem.jpg": {
        "title": "The Cedar Harp Overlooking Jerusalem at Twilight",
        "verse_anchor": "Psalm 137:5–6 · Psalm 122",
        "hotspots": [
            {"x": 32, "y": 60, "icon": "🎵", "label": "Carved Cedar Kinnor (Harp)", "detail": "Chassidus calls melody (Niggun) the 'pen of the soul' — reaching higher than spoken words alone."},
            {"x": 68, "y": 46, "icon": "🏛️", "label": "Golden Jerusalem Skyline", "detail": "Echoes King David's timeless call in Psalm 122: 'Pray for the peace of Jerusalem.'"},
            {"x": 52, "y": 24, "icon": "🌇", "label": "Twilight Clearing Into Gold", "detail": "A reminder that heartfelt song keeps hope alive through every season of exile."},
        ],
        "visual_details": [
            "Carved cedar kinnor resting on warm Jerusalem limestone — bridges private devotion with the collective heartbeat of Zion.",
            "Golden Temple-era skyline glowing at dusk — echoes 'Pray for the peace of Jerusalem.'",
            "Twilight indigo clouds clearing into gold — symbolizes hope that outlasts exile.",
        ],
        "torah_meaning": "Chassidus teaches that music (Niggun) is the 'pen of the soul' — reaching higher than spoken words to awaken joy and yearning.",
        "takeaway": "Keep a melody of hope in your heart; song lifts the spirit where words fall short.",
    },
    "/art/daniel-babylon-window.jpg": {
        "title": "Daniel's Window Facing Jerusalem Beneath Babylonian Stars",
        "verse_anchor": "Daniel 6:11 · Berachot 30a",
        "hotspots": [
            {"x": 50, "y": 42, "icon": "🪟", "label": "Window Open Toward Jerusalem", "detail": "The biblical source (Berachot 30a) for facing Jerusalem (Mizrach) during the Amidah prayer."},
            {"x": 32, "y": 68, "icon": "🪔", "label": "Steady Brass Study Lamp", "detail": "Daniel prayed three times daily even in exile — keeping his inner compass true anywhere on earth."},
            {"x": 68, "y": 24, "icon": "🌌", "label": "Stars Uniting Distant Lands", "detail": "Proves that heartfelt prayer crosses every ocean and border in a single instant."},
        ],
        "visual_details": [
            "Arched eastern palace window open toward Jerusalem — the biblical source for facing Mizrach / Jerusalem during the Amidah prayer.",
            "Single glowing brass lamp on the stone sill — shows quiet daily consistency three times a day even in exile.",
            "Starlit sky uniting distant lands — proves prayer crosses every border instantly.",
        ],
        "torah_meaning": "Daniel didn't wait for ideal conditions to pray — facing Jerusalem three times daily kept his compass true in the heart of Babylon.",
        "takeaway": "No matter where you travel, keep an open window in your heart facing Jerusalem.",
    },
    "/art/nehemiah-walls-dawn.jpg": {
        "title": "Rebuilding the Walls of Jerusalem at Sunrise",
        "verse_anchor": "Nehemiah 4:11–17",
        "hotspots": [
            {"x": 30, "y": 64, "icon": "🧱", "label": "Freshly Dressed Limestone", "detail": "Nehemiah assigned every family to rebuild the exact section of wall right outside their own front door."},
            {"x": 62, "y": 28, "icon": "🌅", "label": "Sunrise Over the Hills", "detail": "Celebrates resilience, teamwork, and turning ruin into renewed community life."},
            {"x": 74, "y": 58, "icon": "🤝", "label": "Cornerstones Joined Together", "detail": "Lasting communities are built patiently stone by stone when each person tends their corner."},
        ],
        "visual_details": [
            "Freshly dressed honey-colored limestone blocks & timber scaffolding — every family rebuilt the section right outside their own door.",
            "Morning sun breaking over the hills — celebrates resilience, teamwork, and renewal after destruction.",
            "Solid cornerstone joints — shows lasting communities are built stone by stone.",
        ],
        "torah_meaning": "Nehemiah's genius was assigning each family to rebuild the piece of wall directly in front of their own home — when everyone tends their corner, the whole city stands strong.",
        "takeaway": "Start rebuilding the world right outside your own front door.",
    },
    "/art/shavuot-bikkurim-basket.jpg": {
        "title": "Bikkurim Basket — The Seven Species of Israel",
        "verse_anchor": "Deuteronomy 8:8, 26:2 · Shavuot",
        "hotspots": [
            {"x": 48, "y": 56, "icon": "🍇", "label": "All Seven Species Together", "detail": "Wheat, barley, grapes, figs, pomegranates, olives & dates — brought to Jerusalem in deep gratitude."},
            {"x": 28, "y": 68, "icon": "🧺", "label": "Simple Woven Reed Basket", "detail": "Mishnah Bikkurim notes rich and poor alike carried their own first-fruits on their shoulder."},
            {"x": 72, "y": 28, "icon": "☀️", "label": "Morning Light of Shavuot", "detail": "Honors Hakarat HaTov — thanking the Source of every gift before enjoying our harvest."},
        ],
        "visual_details": [
            "All Seven Species woven together (wheat, barley, grapes, figs, pomegranates, olives, dates) — brought joyfully to Jerusalem as first-fruits of gratitude.",
            "Simple reed basket on ancient stone — Mishnah Bikkurim notes rich and poor alike carried their basket on their own shoulder.",
            "Warm morning sunlight — honors Shavuot, the anniversary of Receiving the Torah at Sinai.",
        ],
        "torah_meaning": "Bringing the very first ripe fruit as Bikkurim teaches Hakarat HaTov (deep gratitude): before enjoying success, we pause and thank the Source of every gift.",
        "takeaway": "Gratitude is the soil in which every future blessing grows.",
    },
    "/art/rosh-hashanah-shofar.jpg": {
        "title": "Rosh Hashanah — Shofar, Apples & Golden Honey",
        "verse_anchor": "Leviticus 23:24 · Rambam Hilchot Teshuvah 3:4",
        "hotspots": [
            {"x": 34, "y": 54, "icon": "📯", "label": "Curved Ram's Horn Shofar", "detail": "Bent in humility — Rambam says its wordless cry calls: 'Awake, sleepers, and remember your Creator!'"},
            {"x": 66, "y": 66, "icon": "🍯", "label": "Apples & Golden Honey", "detail": "Our timeless prayer for a Shanah Tovah U'Metukah — a year filled with goodness and sweetness."},
            {"x": 52, "y": 28, "icon": "🕯️", "label": "Festival Candlelight", "detail": "Marks the birthday of humanity and a clean, hopeful beginning."},
        ],
        "visual_details": [
            "Curved natural ram's horn shofar — bent in humility, recalling Mount Moriah and awakening the sleeping heart.",
            "Sweet red apples & golden honey on white linen — symbolizes praying for a Shanah Tovah U'Metukah, a good and sweet new year.",
            "Warm candlelight — marks the birthday of humanity and fresh beginnings.",
        ],
        "torah_meaning": "Maimonides writes that the Shofar's simple, wordless cry says: 'Awake, you sleepers, from your slumber! Examine your deeds and remember your Creator.'",
        "takeaway": "Let every new year begin with an honest awakening and a taste of sweetness.",
    },
    "/art/yom-kippur-white-ark.jpg": {
        "title": "Yom Kippur — The White Parochet & Eternal Ner Tamid",
        "verse_anchor": "Isaiah 1:18 · Leviticus 16:30",
        "hotspots": [
            {"x": 50, "y": 58, "icon": "🤍", "label": "White Ark Curtain (Parochet)", "detail": "Isaiah 1:18: 'Though your sins be like scarlet, they shall become white as snow.'"},
            {"x": 50, "y": 22, "icon": "🕯️", "label": "Eternal Light (Ner Tamid)", "detail": "Warm amber flame glowing above — G-d's undying love that never flickers out."},
            {"x": 28, "y": 72, "icon": "🕊️", "label": "Hushed Hour of Ne'ilah", "detail": "Every soul remains fundamentally pure — repentance simply wipes dust off the mirror."},
        ],
        "visual_details": [
            "Pure white Torah Ark curtain (Parochet) — echoes Isaiah's promise: 'Though your sins be like scarlet, they shall become white as snow.'",
            "Warm amber Ner Tamid (Eternal Light) glowing above — symbolizes G-d's undying love that never flickers out.",
            "Hushed sanctuary stillness — evokes Ne'ilah, the closing hour when the gates of mercy open widest.",
        ],
        "torah_meaning": "Rabbi Akiva declared (Yoma 85b): 'Happy are you, O Israel! Before Whom do you purify yourselves, and Who purifies you? Your Father in Heaven!'",
        "takeaway": "Every soul remains fundamentally pure — Yom Kippur simply wipes the dust off the mirror.",
    },
    "/art/havdalah-braided-candle.jpg": {
        "title": "Havdalah — Braided Flame, Silver Cup & Spice Tower",
        "verse_anchor": "Pesachim 103b · Berachot 51b",
        "hotspots": [
            {"x": 32, "y": 36, "icon": "🔥", "label": "Multi-Wick Braided Torch", "detail": "Many individual wicks braided into one bright flame — symbolizing Jewish unity as we step into the new week."},
            {"x": 54, "y": 62, "icon": "🌿", "label": "Silver Besamim Spice Tower", "detail": "Sweet fragrant spices comfort the soul as the extra Shabbat spirit gently departs."},
            {"x": 76, "y": 56, "icon": "🍷", "label": "Overflowing Kiddush Cup", "detail": "Filled to the brim to invoke overflowing blessing for all six workdays ahead."},
        ],
        "visual_details": [
            "Multi-wick braided candle — many individual strands united into one bright torch, symbolizing Jewish unity as we enter the week.",
            "Ornate silver Besamim (spice tower) — sweet fragrance comforts the soul as the extra Shabbat spirit departs.",
            "Overflowing silver wine cup — invokes abundant blessing for the six workdays ahead.",
        ],
        "torah_meaning": "Havdalah doesn't end Shabbat's holiness — it bottles Shabbat's warmth, fragrance, and light so we carry them straight into Sunday morning.",
        "takeaway": "Bring the peace and fragrance of Shabbat with you into the coming week.",
    },
    "/art/torah-scribe-sofer.jpg": {
        "title": "The Sofer's Desk — Blank Kosher Klaf & Quill",
        "verse_anchor": "Shabbat 133b · Kiddushin 30a",
        "hotspots": [
            {"x": 38, "y": 64, "icon": "🪶", "label": "Goose Quill & Kosher Klaf", "detail": "Every single letter of a Sefer Torah is handwritten with sacred intention (Lishmah) — never printed."},
            {"x": 72, "y": 36, "icon": "🕯️", "label": "Warm Study Lamp", "detail": "Recalls 3,300 years of loving precision keeping every syllable unbroken across generations."},
            {"x": 56, "y": 72, "icon": "📜", "label": "Fresh Parchment Waiting", "detail": "Just like a new morning waiting to be inscribed with honesty, learning, and mitzvot."},
        ],
        "visual_details": [
            "Smooth ivory parchment (Klaf) & goose-feather quill — every single letter of a Torah scroll must be written by hand with sacred intention (Lishmah).",
            "Warm study lamp — recalls the care and love invested in preserving every syllable across 3,300 years.",
            "Blank parchment ready for ink — symbolizes each new day waiting to be written with mitzvot.",
        ],
        "torah_meaning": "When Rabbi Ishmael warned Rabbi Meir to be extraordinarily careful as a Sofer, he said: 'If you omit or add a single letter, you affect an entire world!'",
        "takeaway": "Write each day with the same care and sacred intention a scribe gives to parchment.",
    },
    "/art/galilee-kinneret-stars.jpg": {
        "title": "Starlit Kinneret & Hills of Safed — Night Watch of Wisdom",
        "verse_anchor": "Psalm 19:2 · Berachot 3a",
        "hotspots": [
            {"x": 48, "y": 64, "icon": "🌊", "label": "Stars Mirrored on the Kinneret", "detail": "Psalm 19:2: 'The heavens declare the glory of G-d' — calm waters reflect the highest light."},
            {"x": 74, "y": 46, "icon": "🏮", "label": "Hillside Lights of Safed", "detail": "Where Rabbi Yosef Karo wrote the Shulchan Aruch and Rabbi Shlomo Alkabetz composed Lecha Dodi."},
            {"x": 28, "y": 24, "icon": "🌌", "label": "Peaceful Indigo Night Watch", "detail": "Invites quiet evening reflection (Maariv & Tikkun Chatzot) when the mind grows still."},
        ],
        "visual_details": [
            "Constellations mirrored in the glassy waters of the Sea of Galilee — illustrates 'The heavens declare the glory of G-d.'",
            "Warm hillside lights of Safed & Tiberias — historic homes of the Talmud Yerushalmi, Shulchan Aruch, and Kabbalistic renewal.",
            "Deep peaceful indigo — invites quiet evening contemplation (Tikkun Chatzot / Maariv).",
        ],
        "torah_meaning": "In the quiet hills above the Kinneret, Rabbi Yosef Karo codified the Shulchan Aruch and Rabbi Shlomo Alkabetz wrote Lecha Dodi — uniting clear Jewish law with radiant mystical joy.",
        "takeaway": "Even the quietest night reflects the stars when the waters of the mind grow calm.",
    },
    "/art/negev-desert-pillars.jpg": {
        "title": "Canyons of the Paran Wilderness — Forty Years of Trust",
        "verse_anchor": "Numbers 10:12 · Jeremiah 2:2",
        "hotspots": [
            {"x": 30, "y": 54, "icon": "🏜️", "label": "Crimson Sandstone Cliffs", "detail": "Evokes the desert where Israel walked protected by Clouds of Glory, Manna, and Miriam's Well."},
            {"x": 54, "y": 24, "icon": "☀️", "label": "Ownerless Open Wilderness", "detail": "Midrash asks why Torah was given in a desert: so no one owns a monopoly — it belongs to every open heart."},
            {"x": 74, "y": 64, "icon": "🧭", "label": "Path of Resilience & Trust", "detail": "Jeremiah 2:2: 'I remember the kindness of your youth, following Me through an unsown land.'"},
        ],
        "visual_details": [
            "Towering crimson-gold sandstone cliffs — evokes the vast desert where Israel walked protected by Clouds of Glory, Manna, and Miriam's Well.",
            "Warm open desert sky — recalls Jeremiah's tender memory: 'I remember the kindness of your youth, your following Me in the wilderness.'",
            "Sculpted rock formations — teaches endurance and trust through uncertain terrain.",
        ],
        "torah_meaning": "Midrash Rabbah asks why the Torah was given in an ownerless wilderness rather than a walled city: so no one could claim monopoly over Torah — it belongs freely to every open heart.",
        "takeaway": "Wilderness seasons aren't wasted detours; they are where resilience and trust are forged.",
    },
    "/art/jerusalem-western-wall-dawn.jpg": {
        "title": "The Kotel at Pre-Dawn — Stones That Hold Every Prayer",
        "verse_anchor": "Song of Songs 2:9 · Midrash Shemot Rabbah 2:2",
        "hotspots": [
            {"x": 46, "y": 52, "icon": "🧱", "label": "Herodian Limestone Blocks", "detail": "Midrash teaches the Shechinah (Divine Presence) has never departed from the Western Wall."},
            {"x": 68, "y": 38, "icon": "🌿", "label": "Green Leaves From Solid Stone", "detail": "Living caper leaves blooming out of 2,000-year-old stone — emblem of hope growing against all odds."},
            {"x": 28, "y": 72, "icon": "🕊️", "label": "Glistening Pre-Dawn Plaza", "detail": "Holds centuries of whispered prayers rising peacefully toward Heaven."},
        ],
        "visual_details": [
            "Monumental honey-colored Herodian limestone blocks glowing rose-gold at dawn — Midrash teaches the Divine Presence (Shechinah) has never departed from the Western Wall.",
            "Green caper leaves sprouting right from solid stone crevices — a living emblem of Jewish vitality flourishing against all odds.",
            "Quiet glistening plaza stones — reflects centuries of whispered prayers rising toward Heaven.",
        ],
        "torah_meaning": "Even when the outer Temple walls fell, this quiet retaining wall endured for two millennia — teaching that what is built on faith and prayer outlasts every empire.",
        "takeaway": "Like green leaves blooming out of ancient stone, hope always finds a way to grow.",
    },
    "/art/judah-pleads-before-joseph.jpg": {
        "title": "Vayigash — Judah Steps Forward to Plead for Benjamin",
        "verse_anchor": "Genesis 44:18–33 · Rashi & Rambam Hilchot Teshuvah 2:1",
        "hotspots": [
            {"x": 22, "y": 42, "icon": "👑", "label": "Viceroy Joseph Listening Intently", "detail": "Leaning forward with Pharaoh's gold signet ring — watching whether Judah has truly transformed since selling him twenty-two years earlier."},
            {"x": 56, "y": 44, "icon": "🦁", "label": "Judah's Courageous Step (Vayigash)", "detail": "Rashi teaches Judah approached with diplomacy, prayer, and complete self-sacrifice: 'Take me as a servant instead of the lad!'"},
            {"x": 76, "y": 50, "icon": "🛡️", "label": "Benjamin Sheltered by Brotherhood", "detail": "Rambam (Hilchot Teshuvah 2:1): Complete repentance is proven when tested in the exact same situation and choosing loyalty over betrayal."},
        ],
        "visual_details": [
            "Judah stepping boldly forward before the sandstone dais with open palms — offering his own freedom so his younger brother Benjamin can return home to their elderly father.",
            "The gleaming silver goblet (Gavia) resting on the carved stone table between them — the final test that united Rachel's and Leah's children forever.",
            "Viceroy Joseph leaning forward on the throne in restrained emotion — seeing the brothers finally stand as one indivisible family.",
        ],
        "torah_meaning": "When Judah placed himself between danger and Benjamin, he repaired the ancient wound of Joseph's sale — earning kingship for his tribe forever.",
        "takeaway": "True leadership is stepping forward when someone vulnerable needs a defender.",
    },
    "/art/joseph-reveals-ani-yosef.jpg": {
        "title": "Ani Yosef — Joseph Reveals Himself & Forgives His Brothers",
        "verse_anchor": "Genesis 45:1–15 · Rashi & Talmud Chagigah 4b",
        "hotspots": [
            {"x": 35, "y": 42, "icon": "💛", "label": "'Ani Yosef — I Am Joseph!'", "detail": "Genesis 45:3–5: Joseph steps down from his throne with open arms — 'Do not grieve! It was G-d who sent me ahead to preserve life!'"},
            {"x": 22, "y": 32, "icon": "🏛️", "label": "The Emptied Courtyard (Sensitivity)", "detail": "Rashi on Gen 45:1: 'Send everyone out from before me!' — Joseph cleared every Egyptian guard so his brothers would never be shamed in public."},
            {"x": 71, "y": 44, "icon": "🕊️", "label": "Brothers Awed in Silence", "detail": "Talmud Chagigah 4b: Two gentle words — 'I am Joseph' — dissolved twenty-two years of guilt into awe, tears, and healing."},
        ],
        "visual_details": [
            "Joseph stepping down off his royal throne in white-and-gold linen with outstretched arms — choosing compassion over revenge at the height of his power.",
            "Wide sunlit sandstone doorways opening onto a completely empty Egyptian courtyard — preserving his brothers' dignity in private.",
            "Warm diagonal shafts of clerestory sunlight illuminating Benjamin stepping forward and the brothers standing in hushed wonder.",
        ],
        "torah_meaning": "Joseph didn't merely forgive his brothers; he reframed twenty-two years of suffering through Emunah (faith): 'You meant it for harm, yet G-d wove it for life.'",
        "takeaway": "Real greatness protects another person's dignity even when you hold all the power.",
    },
    "/art/pharaoh-wagons-jacob-hebron.jpg": {
        "title": "Pharaoh's Cedar Wagons (Agalot) — Jacob's Spirit Revives",
        "verse_anchor": "Genesis 45:25–28 · Rashi on Eglah Arufah",
        "hotspots": [
            {"x": 22, "y": 38, "icon": "✨", "label": "Jacob's Prophetic Spirit Revives", "detail": "Genesis 45:27 ('VaTechi Ruach Yaakov'): Rashi explains the Shechinah had departed during 22 years of grief and instantly returned in joy!"},
            {"x": 66, "y": 58, "icon": "🛞", "label": "Royal Wagons (Agalot · Secret Sign)", "detail": "Rashi's famous insight: Wagons (Agalot) hinted to Eglah Arufah — the exact Torah lesson Jacob and Joseph studied together before parting!"},
            {"x": 74, "y": 24, "icon": "🌿", "label": "Sunlit Hills of Hebron", "detail": "Proves that a single shared Torah lesson remembered across decades can rekindle a parent's entire soul."},
        ],
        "visual_details": [
            "Elderly Patriarch Jacob standing beneath the Hebron oak with hand over heart and eyes lifted heavenward — his spirit suddenly renewed.",
            "Ox-drawn cedar wagons laden with grain, amphorae, and rich garments winding up the sunlit Judean ridge.",
            "Two sons gesturing joyfully down the valley road as twenty-two years of sorrow give way to light.",
        ],
        "torah_meaning": "Jacob wasn't convinced by royal wealth alone; he believed Joseph was spiritually alive the moment he recognized their shared Torah study encoded in the wagons (Agalot).",
        "takeaway": "The Torah we teach our children becomes the unbreakable sign that guides them home.",
    },
    "/art/jacob-joseph-reunion-goshen.jpg": {
        "title": "Jacob & Joseph Reunited in Goshen — Reciting Shema in Joy",
        "verse_anchor": "Genesis 46:28–30 · Rashi on Shema & Honor",
        "hotspots": [
            {"x": 42, "y": 36, "icon": "🤍", "label": "Tearful Embrace & Reciting Shema", "detail": "Rashi on Gen 46:29: While Joseph wept on his father's neck, Jacob recited Shema Yisrael — channeling his greatest joy straight to G-d!"},
            {"x": 16, "y": 46, "icon": "🐎", "label": "Joseph Harnessed His Own Chariot", "detail": "Genesis 46:29: Though Viceroy of Egypt with countless servants, Joseph harnessed his own horses out of boundless honor (Kibbud Av)."},
            {"x": 74, "y": 48, "icon": "🌴", "label": "Goshen — A Yeshivah First", "detail": "Rashi on Gen 46:28: Jacob sent Judah ahead to establish a House of Torah Study in Goshen before unpacking a single tent."},
        ],
        "visual_details": [
            "Joseph bowing his head reverently onto elderly Jacob's shoulder in golden afternoon light after twenty-two years apart.",
            "Joseph's bronze-and-cedar chariot and two white horses halted peacefully along the palm-lined Nile track.",
            "The seventy souls of Jacob's household, wagons, flocks, and woven tents settling beside the lush green pasturelands of Goshen.",
        ],
        "torah_meaning": "Before entering exile in Egypt, Jacob built a House of Study in Goshen and greeted his son with the Shema — ensuring Jewish identity would shine unharmed.",
        "takeaway": "When life reaches its brightest peak, dedicate that joy to G-d and build spaces of learning.",
    },
    "/art/jacob-blessing-ephraim-menashe.jpg": {
        "title": "Vayechi — Jacob Blessing Ephraim & Menashe (Friday Night Blessing)",
        "verse_anchor": "Genesis 48:13–20 · Rashi & Talmud Berachot 20a",
        "hotspots": [
            {"x": 38, "y": 38, "icon": "🤲", "label": "Jacob's Deliberate Blessing (Sikel Et Yadav)", "detail": "Genesis 48:14: Jacob intentionally honored younger Ephraim alongside elder Menashe — seeing each child's unique spiritual destiny."},
            {"x": 56, "y": 54, "icon": "✨", "label": "Ephraim & Menashe — Timeless Friday Night Blessing", "detail": "For 3,500 years Jewish parents bless their sons every Shabbat eve: 'May G-d make you like Ephraim and Menashe' — the first brothers who never quarreled!"},
            {"x": 80, "y": 42, "icon": "🕯️", "label": "Joseph Watching Beside the Oil Lamp", "detail": "Born and raised in Egyptian exile yet wholly faithful to their grandfather's Torah — proving Jewish identity can flourish anywhere."},
        ],
        "visual_details": [
            "Elderly Patriarch Jacob seated on a woven cedar couch in Goshen laying his hands with serene love upon his two bowing grandsons.",
            "Ephraim and Menashe kneeling in harmony side by side — the first brothers in Genesis who celebrate each other's blessing without envy.",
            "Viceroy Joseph standing beside a glowing clay oil lamp — watching his Egyptian-born children become the eternal model for Jewish children everywhere.",
        ],
        "torah_meaning": "Why do parents bless their children to be like Ephraim and Menashe rather than Abraham or Isaac? Because Ephraim and Menashe grew up inside Egypt yet stayed proud, harmonious Jews.",
        "takeaway": "The greatest legacy a family can build is siblings who lift one another up in harmony.",
    },
    "/art/jacob-blessing-twelve-tribes.jpg": {
        "title": "Vayechi — Jacob Gathering All Twelve Tribes in Unity",
        "verse_anchor": "Genesis 49:1–28 · Rashi & Talmud Pesachim 56a",
        "hotspots": [
            {"x": 22, "y": 42, "icon": "👑", "label": "Patriarch Jacob's Final Blessing", "detail": "Talmud Pesachim 56a: Before blessing them, all twelve sons answered Jacob in unison: 'Shema Yisrael!' — confirming one unbroken faith."},
            {"x": 62, "y": 48, "icon": "🤝", "label": "Twelve Unique Tribes, One Family", "detail": "Genesis 49:28: Each son received a blessing tailored to his own gift (Judah's courage, Issachar's study, Zebulun's commerce, Joseph's resilience) — yet all shared in one collective blessing."},
            {"x": 76, "y": 26, "icon": "🌴", "label": "Sunlit Horizon of Goshen", "detail": "Rashi explains 'Vayechi' ('And he lived'): Jacob's final seventeen years in Egypt were his most peaceful because his family was finally united."},
        ],
        "visual_details": [
            "All twelve distinct Israelite sons gathered in a reverent semi-circle around Jacob's cedar couch under golden shafts of late-afternoon sunlight.",
            "Joseph in noble white-and-gold linen kneeling beside crimson-cloaked Judah — the two pillars of Jewish leadership reconciled forever.",
            "Tall arched window opening onto calm sunlit waters and date palms of Goshen — symbolizing peace after a lifetime of trials.",
        ],
        "torah_meaning": "Unity does not mean uniformity: Jacob gave every tribe its own distinct strength, yet blessed them together so every gift serves the entire community.",
        "takeaway": "A community grows unbreakable when twelve different strengths stand together in one circle.",
    },
    "/art/hebron-machpelah-procession.jpg": {
        "title": "Vayechi — Ascending to Hebron & the Cave of Machpelah (Chazak!)",
        "verse_anchor": "Genesis 50:7–26 · Completion of Sefer Bereshit",
        "hotspots": [
            {"x": 76, "y": 38, "icon": "⛰️", "label": "Cave of Machpelah in Hebron", "detail": "Ancient resting place of Abraham & Sarah, Isaac & Rebecca, Jacob & Leah — anchoring Israel's eternal bond to the Land of Israel."},
            {"x": 44, "y": 66, "icon": "🛞", "label": "Dignified Procession of All Twelve Brothers", "detail": "Genesis 50:12–13: All twelve sons carried their father home in quiet dignity, honoring his final wish without discord."},
            {"x": 24, "y": 24, "icon": "🌅", "label": "Dawn of Eternal Promise (Chazak!)", "detail": "Genesis 50:24: Joseph concludes Sefer Bereshit with unwavering hope — 'G-d will surely remember you and bring you up to the Land!' Chazak Chazak VeNitchazek!"},
        ],
        "visual_details": [
            "Monumental unadorned limestone entrance of the Cave of Machpelah framed by ancient gnarled olive trees on the sunlit hillside of Hebron.",
            "All twelve brothers walking in solemn unity alongside draped cedar wagons and respectful Egyptian chariots up the stone-walled valley road.",
            "Rose-gold Judean dawn breaking over terraced hills — marking the triumphant completion of the Book of Genesis.",
        ],
        "torah_meaning": "When finishing Sefer Bereshit, the entire synagogue rises and proclaims 'Chazak, Chazak, VeNitchazek!' — Be strong, be strong, and let us strengthen one another!",
        "takeaway": "Every ending in Torah is the dawn of a stronger beginning.",
    },
    "/art/egypt-bondage-pithom-ramses.jpg": {
        "title": "Shemot — Pithom, Ramses & the Courage of Shifrah & Puah",
        "verse_anchor": "Exodus 1:8–17 · Rashi & Talmud Sotah 11b",
        "hotspots": [
            {"x": 20, "y": 58, "icon": "🧱", "label": "Storehouse Cities of Pithom & Ramses", "detail": "Exodus 1:11–12: Though Pharaoh imposed crushing mud-brick labor, 'the more they afflicted them, the more they multiplied and spread.'"},
            {"x": 77, "y": 62, "icon": "🕊️", "label": "Midwives Shifrah & Puah (Yocheved & Miriam)", "detail": "Rashi & Sotah 11b: Defying Pharaoh's decree out of reverence for G-d, they risked their lives to cradle, nourish, and save every Hebrew newborn."},
            {"x": 58, "y": 72, "icon": "🕯️", "label": "Lamp of Faith in Exile", "detail": "Talmud Sotah 11b: 'In the merit of the righteous women of that generation, Israel was redeemed from Egypt!'"},
        ],
        "visual_details": [
            "Dignified Hebrew laborers carrying sun-baked mud bricks and woven baskets toward the sandstone storehouse walls of Pithom and Ramses under golden Egyptian dusk.",
            "Shifrah and Puah (identified by Rashi as Yocheved and Miriam) sheltered beneath a stone Goshen archway, tenderly cradling a peaceful swaddled newborn beside a warm oil lamp.",
            "Golden amber sunset clouds breaking over distant palms and the quiet Nile horizon — proclaiming that redemption begins in quiet acts of moral courage.",
        ],
        "torah_meaning": "The first recorded act of civil disobedience in human history belonged to two Hebrew midwives who answered a higher moral law than Pharaoh's throne.",
        "takeaway": "One quiet act of compassion and courage can outshine an entire empire's cruelty.",
    },
    "/art/moses-basket-nile-reeds.jpg": {
        "title": "Shemot — Moses in the Basket of Reeds & Miriam's Watch",
        "verse_anchor": "Exodus 2:3–10 · Rashi & Talmud Sotah 12a–12b",
        "hotspots": [
            {"x": 38, "y": 73, "icon": "🧺", "label": "Papyrus Ark (Tevat Gome)", "detail": "Rashi on Ex 2:3: Yocheved waterproofed the basket with clay inside and pitch outside so baby Moses would not even smell harsh tar — tender care in every detail."},
            {"x": 65, "y": 42, "icon": "👑", "label": "Batyah's Compassionate Reach", "detail": "Talmud Sotah 12b: Pharaoh's daughter Batyah ('Daughter of G-d') defied her father's decree to draw Moses from the water — earning the name 'Moshe' forever."},
            {"x": 15, "y": 34, "icon": "🌿", "label": "Miriam Watching Faithfully From Afar", "detail": "Exodus 2:4: Young Miriam waited patiently among the Nile reeds to watch over her brother — and years later the entire nation waited for her in the wilderness (Sotah 11a)."},
        ],
        "visual_details": [
            "A woven waterproof papyrus basket (Tevat Gome) floating calmly among blooming Nile water lilies, cradling sleeping baby Moses wrapped in soft cream linen.",
            "Pharaoh's daughter Batyah stepping down sunlit riverside sandstone steps in modest royal robes, extending her hands tenderly toward the basket.",
            "Young Miriam standing watchfully among tall riverside papyrus reeds on the left bank — ready to reunite Moses with his own mother Yocheved.",
        ],
        "torah_meaning": "Because Batyah reached out her hand even when the basket seemed impossibly far away, Heaven stretched her reach — teaching us never to hold back from doing good just because the goal seems out of reach.",
        "takeaway": "Reach out with compassion even when the distance looks impossible — Heaven meets your outstretched hand.",
    },
    "/art/moses-staff-serpent-horeb.jpg": {
        "title": "Shemot — The Shepherd's Staff Transformed at Mount Horeb",
        "verse_anchor": "Exodus 3:5–4:3 · Rashi & Midrash Shemot Rabbah 2:2",
        "hotspots": [
            {"x": 27, "y": 44, "icon": "🏜️", "label": "Barefoot Shepherd on Holy Ground", "detail": "Exodus 3:5 & Midrash: G-d chose Moses after watching him tenderly carry a stray lamb on his shoulders — true leadership begins with humility and mercy."},
            {"x": 53, "y": 79, "icon": "🪄", "label": "Staff Turned Serpent (Exodus 4:3)", "detail": "Rashi: The humble wooden staff becomes the Matteh HaElokim ('Staff of G-d') — proving that ordinary tools become miraculous when dedicated to freeing others."},
            {"x": 76, "y": 45, "icon": "🔥", "label": "Unconsumed Burning Thornbush", "detail": "Midrash Shemot Rabbah 2:5: G-d appeared in a lowly thornbush — not a towering cedar — to show 'I am with Israel in their distress,' and their flame will never be extinguished."},
        ],
        "visual_details": [
            "Humble eighty-year-old Moses standing barefoot on rocky Sinai stone with his leather sandals neatly set aside, hand pressed to his heart in awe.",
            "His carved shepherd's staff transforming mid-length into a golden-brown coiled desert serpent across the warm stone floor.",
            "A modest green desert thornbush blazing with living golden fire without charring a single leaf, while Moses' flock rests peacefully in the twilight valley.",
        ],
        "torah_meaning": "Moses first protested 'Who am I to go to Pharaoh?' — and precisely that humility made him the only shepherd worthy of leading Israel to Sinai.",
        "takeaway": "What looks like an ordinary wooden staff in your hand can liberate a nation when offered in service of G-d.",
    },
    "/art/moses-aaron-before-pharaoh.jpg": {
        "title": "Shemot — 'Let My People Go!' Moses & Aaron Before Pharaoh",
        "verse_anchor": "Exodus 4:27–5:8 · Rashi & Midrash Shemot Rabbah 5:14",
        "hotspots": [
            {"x": 25, "y": 42, "icon": "🪄", "label": "Moses Bearing the Shepherd's Staff", "detail": "Exodus 5:1: Eighty-year-old Moses enters Pharaoh's palace armed only with a simple wooden staff and unshakable moral truth — 'Let My people go!'"},
            {"x": 41, "y": 46, "icon": "🤝", "label": "Aaron — Brotherly Unity Without Jealousy", "detail": "Rashi on Ex 4:14: Though Aaron was older and Egypt's existing prophet, his heart rejoiced genuinely at Moses' mission — earning the Breastplate (Choshen) over his heart forever."},
            {"x": 78, "y": 44, "icon": "🏛️", "label": "Pharaoh's Pride & Passing Power", "detail": "Exodus 5:2: Pharaoh sneered 'Who is Hashem?' — yet Egypt's stone throne turned to dust while the Torah spoken by two humble brothers endures eternally."},
        ],
        "visual_details": [
            "Elderly Moses in a weathered shepherd's mantle gripping his upright wooden staff, standing beside older brother Aaron in dignified indigo-and-cream robes.",
            "Pharaoh seated rigidly atop a three-step sandstone-and-gold throne flanked by silent royal advisors in shadow.",
            "Golden diagonal Egyptian sunlight pouring through monumental unadorned sandstone columns directly onto Moses and Aaron.",
        ],
        "torah_meaning": "Where Cain and Abel clashed and Joseph's brothers envied one another, Moses and Aaron finally healed Jewish brotherhood — standing side by side with zero jealousy to redeem Israel.",
        "takeaway": "When brothers stand together without ego, even the proudest throne on earth must eventually yield.",
    },
    "/art/vaera-nile-waters-blood.jpg": {
        "title": "Vaera — Aaron Strikes the Nile & the Lesson of Gratitude (Hakarat HaTov)",
        "verse_anchor": "Exodus 7:19–25 · Rashi on Ex 7:19",
        "hotspots": [
            {"x": 28, "y": 42, "icon": "🪄", "label": "Aaron Stretches the Staff (Hakarat HaTov)", "detail": "Rashi on Ex 7:19: Moses did not strike the Nile himself because the river protected him as a baby in his basket — teaching gratitude even toward inanimate nature!"},
            {"x": 58, "y": 82, "icon": "🌊", "label": "The Nile Turned Crimson (Dam)", "detail": "Exodus 7:20: Egypt worshipped the Nile as its source of wealth — the very first plague revealed that all sustenance flows from G-d alone."},
            {"x": 85, "y": 40, "icon": "👑", "label": "Pharaoh's Stunned Witness", "detail": "Midrash Shemot Rabbah 9:9: Pharaoh slipped out to the Nile at dawn claiming divinity, yet stood helpless before the Creator of heaven and earth."},
        ],
        "visual_details": [
            "Aaron stepping to the water's edge in indigo-and-cream robes extending the staff, while Moses stands humbly behind him with hands folded in quiet gratitude.",
            "Swirling crimson-vermilion currents spreading across the teal-blue Nile waters beneath golden dawn clouds.",
            "Pharaoh and two shaken attendants standing atop plain sandstone river steps gazing down at the transformed river.",
        ],
        "torah_meaning": "If the Torah commands us to show gratitude (Hakarat HaTov) even to river water that cannot feel, how much deeper must our gratitude be toward our parents, teachers, friends, and G-d!",
        "takeaway": "Never forget who sheltered you when you were vulnerable — gratitude is the foundation of greatness.",
    },
    "/art/vaera-goshen-light-distinction.jpg": {
        "title": "Vaera — The Miracle of Goshen Spared (Haflayah)",
        "verse_anchor": "Exodus 8:18–9:4 · Midrash Shemot Rabbah 11:3",
        "hotspots": [
            {"x": 22, "y": 72, "icon": "🌿", "label": "Sunlit Pastures of Goshen", "detail": "Exodus 8:18: 'On that day I will set apart the land of Goshen where My people dwell' — calm golden peace and safe flocks amidst turmoil."},
            {"x": 49, "y": 36, "icon": "✨", "label": "The Miracle of Distinction (Haflayah)", "detail": "Rashi explains the plagues stopped at an invisible spiritual border so Egypt would recognize Hashgachah Pratit — G-d's personal, loving care."},
            {"x": 81, "y": 46, "icon": "🏛️", "label": "Shadowed Towers of Egypt", "detail": "Exodus 8:19: Even Egypt's own magicians were forced to admit, 'Etzba Elokim Hi — This is the finger of G-d!'"},
        ],
        "visual_details": [
            "Sun-drenched green fields of Goshen where a Hebrew family stands peacefully outside their mud-brick home surrounded by calmly grazing sheep and olive trees.",
            "A sharp atmospheric line over the Nile separating warm sunlit sky on the left from brooding slate-indigo storm clouds on the right.",
            "Unadorned sandstone Egyptian fortress walls and colonnades cast in dark stormy shadow across the valley.",
        ],
        "torah_meaning": "Even in the heart of a turbulent world, a home filled with Torah, kindness, and Shabbat peace becomes its own sunlit Goshen.",
        "takeaway": "External storms cannot dim the light inside a faithful home.",
    },
    "/art/vaera-hail-fire-ice-egypt.jpg": {
        "title": "Vaera — Fire Inside Ice: The Seventh Plague of Hail",
        "verse_anchor": "Exodus 9:23–26 · Rashi on Esh Mitlakachat",
        "hotspots": [
            {"x": 33, "y": 38, "icon": "🪄", "label": "Moses Raises the Staff Toward Heaven", "detail": "Exodus 9:23: Moses warned Egypt in advance so anyone who feared G-d could bring their servants and livestock indoors to safety."},
            {"x": 79, "y": 30, "icon": "❄️", "label": "Fire Burning Inside Ice (Peace of Opposites)", "detail": "Rashi on Ex 9:24: Fire and water are natural opposites, yet both made peace inside every hailstone to fulfill the Creator's will!"},
            {"x": 11, "y": 70, "icon": "🐑", "label": "Goshen Sheltered Beneath Sunbeams", "detail": "Exodus 9:26: 'Only in the land of Goshen, where the Children of Israel were, there was no hail.'"},
        ],
        "visual_details": [
            "Elderly bearded Moses standing on a rocky ridge raising his carved wooden staff skyward as wind lifts his wool cloak.",
            "Translucent crystalline hailstones streaking through dramatic thunderclouds with glowing golden fire visibly burning right inside the ice.",
            "An untouched golden corner of Goshen in the far-left valley where white sheep graze calmly beneath warm sunbeams and olive trees.",
        ],
        "torah_meaning": "Chassidic masters teach: just as fire and water united inside the hail to serve G-d, our fiery passion and cool intellect achieve peace when united around a higher purpose.",
        "takeaway": "When opposites unite for a higher purpose, even fire and ice make peace.",
    },
    "/art/bo-darkness-light-goshen.jpg": {
        "title": "Bo — The Ninth Plague of Darkness & Light in Every Israelite Dwelling",
        "verse_anchor": "Exodus 10:21–23 · Chiddushei HaRim & Rashi",
        "hotspots": [
            {"x": 28, "y": 58, "icon": "🕯️", "label": "Light in Every Israelite Dwelling", "detail": "Exodus 10:23: 'Yet all the Children of Israel had light in their dwellings' — families calmly baking unleavened bread and packing travel bundles in warm unity."},
            {"x": 53, "y": 42, "icon": "✨", "label": "Threshold of Light & Darkness", "detail": "Rashi explains the darkness was palpable and tangible — yet stopped cleanly at the doorway of every faithful Jewish home."},
            {"x": 82, "y": 44, "icon": "🌑", "label": "Egypt's Palpable Darkness ('Could Not See His Brother')", "detail": "Chiddushei HaRim teaches: the deepest darkness is not lack of sunlight — it is when a person cannot see his brother's pain or rise from his own place to help!"},
        ],
        "visual_details": [
            "A warmly illuminated mud-brick Goshen home glowing with terracotta oil lamps and hearth fire as father, mother, and children prepare linen travel bundles and flatbread together.",
            "Plain weathered stone window and arched threshold framing the sharp supernatural boundary between interior golden warmth and midnight darkness outside.",
            "Unadorned Egyptian sandstone palace towers across the dark Nile swallowed in velvety midnight-indigo silence.",
        ],
        "torah_meaning": "The Torah defines Egypt's darkness in relational terms: 'No person saw his brother.' Seeing one another with empathy is itself the light of redemption.",
        "takeaway": "Real light begins the moment you truly see your neighbor and rise to help.",
    },
    "/art/bo-kiddush-hachodesh-new-moon.jpg": {
        "title": "Bo — HaChodesh HaZeh Lachem: Sanctifying the New Moon of Nisan",
        "verse_anchor": "Exodus 12:1–2 · Rashi & Sforno on Sacred Time",
        "hotspots": [
            {"x": 30, "y": 42, "icon": "🪄", "label": "Moses & Aaron Teaching the First National Mitzvah", "detail": "Rashi's very first comment on the entire Torah asks why Genesis wasn't skipped to start right here — because sanctifying the New Moon is the first mitzvah given to Israel as a nation!"},
            {"x": 59, "y": 17, "icon": "🌙", "label": "Crescent New Moon of Nisan (Renewal)", "detail": "Sforno explains: a slave never owns his own clock — by entrusting Israel to sanctify each New Moon, G-d made us free partners in sanctifying time itself."},
            {"x": 76, "y": 66, "icon": "🌿", "label": "Israel Gathered in Hope (Like the Moon)", "detail": "Midrash: Israel is compared to the moon — even when it wanes to a thin sliver in exile, it is destined to renew and shine in full brilliance."},
        ],
        "visual_details": [
            "Moses holding his shepherd's staff beside Aaron on a Goshen hilltop, gesturing gently toward the evening western sky.",
            "A delicate luminous silver crescent New Moon rising cleanly in a velvety sapphire twilight sky above a rose-gold horizon.",
            "Multi-generational Israelite families and elders gathered peacefully among palms and olive trees beside the Nile, lifting their eyes in joyful renewal.",
        ],
        "torah_meaning": "Before Israel took a single step out of Egypt, they were given the mitzvah of Rosh Chodesh — teaching that freedom starts inside the mind when we claim ownership of our time.",
        "takeaway": "Like the New Moon, no setback is final — every month invites a brand-new beginning.",
    },
    "/art/bo-exodus-egypt-dawn.jpg": {
        "title": "Bo — Yetziat Mitzrayim: The Exodus From Egypt at Golden Dawn",
        "verse_anchor": "Exodus 12:31–42 · Exodus 13:21",
        "hotspots": [
            {"x": 38, "y": 50, "icon": "🚶", "label": "Moses & Aaron Leading Israel With a High Hand", "detail": "Exodus 12:37 & 14:8: After 210 years of bondage, every generation — grandparents, parents, and children — marched out together with dignity and courage."},
            {"x": 57, "y": 45, "icon": "🥖", "label": "Kneading Troughs & Unleavened Dough (Matzah)", "detail": "Exodus 12:34: They carried their dough wrapped in linen upon their shoulders before it could rise — trusting G-d enough to step into the desert without waiting."},
            {"x": 78, "y": 28, "icon": "☁️", "label": "Sunlit Pillar of Cloud Ahead (Amud HeAnan)", "detail": "Exodus 13:21: A luminous cloud pillar guided Israel by day along the open road to Sinai, leaving Egypt's receding sandstone gates behind forever."},
        ],
        "visual_details": [
            "Moses gripping his wooden staff beside Aaron leading multi-generational Israelite families and flocks forward along the golden morning road.",
            "Young men carrying wooden kneading troughs wrapped in woven linen high on their shoulders — immortalized every Pesach in Matzah.",
            "The unadorned fortress walls of Ramses receding into cool shadow on the left while a tall sunlit cloud pillar rises into golden sunrise on the right.",
        ],
        "torah_meaning": "Every single day in the Shema — morning and evening — we recall this dawn march out of Egypt, because freedom is not a one-time history lesson; it is a daily spiritual practice.",
        "takeaway": "Step forward into the morning with faith, carrying every generation with you.",
    },
    "/art/beshalach-song-of-the-sea.jpg": {
        "title": "Beshalach — Shirat HaYam: The Song of the Sea & Miriam's Timbrels",
        "verse_anchor": "Exodus 15:1–21 · Rashi & Mechilta on Faith-Filled Song",
        "hotspots": [
            {"x": 27, "y": 38, "icon": "🎶", "label": "Moses Leading Az Yashir Moshe", "detail": "Exodus 15:1: 'Then Moses and the Children of Israel will sing' — Rashi notes the future tense teaches that the Song of the Sea echoes through every generation of Jewish redemption."},
            {"x": 63, "y": 42, "icon": "🥁", "label": "Miriam & the Women With Bronze Timbrels", "detail": "Exodus 15:20 & Rashi: Why did the women carry timbrels out of slavery? Because the righteous women of Israel were so certain of miracles that they packed musical instruments before leaving Egypt!"},
            {"x": 75, "y": 24, "icon": "🌅", "label": "Calmed Waters of the Sea of Reeds at Dawn", "detail": "Exodus 14:30–31: Seeing the tranquil dawn waves behind them, Israel rose from raw survival to awe, gratitude, and collective song ('Zeh Keili VeAnveihu')."},
        ],
        "visual_details": [
            "Moses holding his wooden shepherd's staff with arms raised in gratitude on the eastern shore as bearded Israelite elders join the chorus of praise.",
            "Miriam and modestly robed Israelite women in terracotta, sapphire, and cream shawls lifting hammered bronze hand-drums (tupim) in joyous celebration.",
            "The shimmering turquoise Sea of Reeds calm beneath a golden-amber sunrise and distant Sinai ridges.",
        ],
        "torah_meaning": "True faith packs its tambourine before the sea even splits — celebrating deliverance in advance with courage and song.",
        "takeaway": "Bring gratitude and song into the journey before the miracle is even complete.",
    },
    "/art/beshalach-manna-wilderness-dawn.jpg": {
        "title": "Beshalach — Bread From Heaven: Gathering the Manna at Dawn",
        "verse_anchor": "Exodus 16:13–26 · Talmud Yoma 75a & Rashi",
        "hotspots": [
            {"x": 22, "y": 71, "icon": "❄️", "label": "Pearl-Like Manna Between Two Layers of Dew", "detail": "Exodus 16:14 & Rashi: Dew fell beneath and above the Manna, preserving each crystalline grain in purity like a precious jewel resting inside a velvet box."},
            {"x": 58, "y": 73, "icon": "🧺", "label": "Daily Omer Baskets & Bitachon (Trust)", "detail": "Exodus 16:16–18: Every person gathered exactly one omer for that single day — training a newly freed nation in daily trust and introducing Shabbat's Friday double portion (Lechem Mishneh)."},
            {"x": 70, "y": 24, "icon": "☁️", "label": "Pillar of Cloud Rising in Sinai Dawn", "detail": "Exodus 16:10: The luminous cloud above the wilderness camp reminded Israel that even in an arid desert, Divine providence sustains every soul."},
        ],
        "visual_details": [
            "Glistening pearl-white flakes of Manna blanketing the Sinai sand as morning mist lifts in early golden sunlight.",
            "Multi-generational Israelite families kneeling beside woven tents, carefully filling reed omer baskets and bronze bowls together.",
            "A serene vertical mist rising toward the amber sunrise above rose-ochre Sinai sandstone cliffs.",
        ],
        "torah_meaning": "The Sages teach: 'Torah was given only to those who ate the Manna' — because serenity of heart comes from knowing sustenance is gifted day by day.",
        "takeaway": "Focus fully on today's portion with gratitude; tomorrow's blessing is already prepared.",
    },
    "/art/beshalach-water-from-rock-horeb.jpg": {
        "title": "Beshalach — Living Water From the Rock at Horeb (Be'er Miriam)",
        "verse_anchor": "Exodus 17:3–7 · Rashi & Talmud Taanit 9a",
        "hotspots": [
            {"x": 31, "y": 38, "icon": "🪄", "label": "Moses Striking the Cliff Before the Elders", "detail": "Exodus 17:5–6 & Rashi: G-d told Moses to use the exact same staff that turned the Nile to blood — proving that the staff of judgment is equally an instrument of life and mercy."},
            {"x": 46, "y": 45, "icon": "💧", "label": "Living Streams Bursting From Granite (Well of Miriam)", "detail": "Talmud Taanit 9a: In the merit of Miriam's song and faith, a miraculous traveling well of fresh water accompanied Israel through forty years in the desert."},
            {"x": 77, "y": 73, "icon": "🏺", "label": "Families Drawing Fresh Water in Gratitude", "detail": "Exodus 17:6: Parched parents and children fill terracotta pitchers from the foaming desert stream — transforming anxious thirst into renewed trust."},
        ],
        "visual_details": [
            "Moses standing beside the bearded Elders of Israel at Horeb, raising his shepherd's staff against the towering rose-ochre cliff.",
            "A bright, foaming cascade of living water bursting cleanly out of the stone cleft and rushing over sun-baked boulders.",
            "Relieved Israelite families in modest linen cloaks kneeling by the fresh rivulet, pouring water into clay pitchers and tending a thirsty child.",
        ],
        "torah_meaning": "Even the hardest stone in the driest canyon holds a hidden spring waiting for faithful leadership to unlock it.",
        "takeaway": "Never mistake a dry season for an empty landscape — living water can burst from solid rock.",
    },
    "/art/yitro-counsel-judges-tents.jpg": {
        "title": "Yitro — Jethro's Wise Counsel: Sharing Leadership & Courts of Truth",
        "verse_anchor": "Exodus 18:13–24 · Rashi & Pirkei Avot 4:1",
        "hotspots": [
            {"x": 34, "y": 54, "icon": "🤝", "label": "Moses Listening Humbly to Jethro", "detail": "Exodus 18:24 & Pirkei Avot 4:1: 'Who is wise? One who learns from every person.' Even the greatest prophet in history listened openly to his father-in-law's practical counsel."},
            {"x": 63, "y": 50, "icon": "⏳", "label": "Israel Waiting From Morning Until Evening", "detail": "Exodus 18:13–18: Jethro saw the long line standing all day and warned, 'You will surely wear out — both you and this people.' Sustainable justice requires building systems, not solo heroism."},
            {"x": 86, "y": 61, "icon": "⚖️", "label": "Circle of Truth-Seeking Elders (Judges)", "detail": "Exodus 18:21: Jethro's timeless four criteria for judges — capable, G-d-fearing people of truth who despise unjust gain, seated across every neighborhood to bring peace near to the people."},
        ],
        "visual_details": [
            "Moses seated humbly beneath a shaded goat-hair tent awning listening intently as silver-bearded Jethro leans forward in wise counsel.",
            "A patient, sunlit line of modestly dressed Israelite men and women carrying clay jars while awaiting guidance.",
            "Bearded elders seated in a respectful circle beneath a neighboring desert canopy, symbolizing decentralized courts of justice.",
        ],
        "torah_meaning": "The Torah names the very portion of the Ten Commandments after Jethro — teaching that humility, hospitality, and wise counsel are the gateway to receiving Torah.",
        "takeaway": "True leadership empowers others to share the weight of justice rather than carrying it alone.",
    },
    "/art/yitro-encampment-mount-sinai.jpg": {
        "title": "Yitro — K'Ish Echad B'Lev Echad: Israel Encamped in Unity at Sinai",
        "verse_anchor": "Exodus 19:1–12 · Rashi on Singular Unity",
        "hotspots": [
            {"x": 25, "y": 75, "icon": "🤍", "label": "Like One Person With One Heart (Unity)", "detail": "Exodus 19:2 & Rashi: At every earlier camp the Torah uses the plural 'they encamped'; only at Sinai does it switch to the singular 'Israel encamped' — like one person with one heart!"},
            {"x": 58, "y": 55, "icon": "🪨", "label": "Stone Perimeter Boundary (Hagbalah)", "detail": "Exodus 19:12: Setting clear, respectful boundaries around the foot of Mount Sinai prepared the entire nation to approach holiness with mindfulness and awe."},
            {"x": 71, "y": 28, "icon": "⛰️", "label": "Humble Mount Sinai in Golden Light", "detail": "Midrash Bereishit Rabbah: Lofty peaks competed to host the Torah, yet G-d chose modest Mount Sinai — teaching that wisdom rests only where humility lives."},
        ],
        "visual_details": [
            "Unified Israelite families gathered outside goat-hair tents in warm fellowship, folding and preparing clean white linen garments for the third day.",
            "An orderly crescent of desert tents stretching across the golden plain behind a neat stone perimeter line.",
            "The rose-ochre granite ridge of Mount Sinai rising calmly against a clear late-afternoon amber and twilight-indigo sky.",
        ],
        "torah_meaning": "Unity was not an afterthought to receiving the Torah — it was the prerequisite. Only when all quarrels ceased did Israel become ready to hear Sinai's voice.",
        "takeaway": "Peace and unity within a community create the vessel capable of receiving lasting wisdom.",
    },
    "/art/yitro-matan-torah-sinai-shofar.jpg": {
        "title": "Yitro — Matan Torah: Thunder, Shofar & National Revelation at Sinai",
        "verse_anchor": "Exodus 19:16–20:14 · Rambam & Kuzari on Public Revelation",
        "hotspots": [
            {"x": 31, "y": 25, "icon": "⚡", "label": "Clouds, Lightning & Ever-Growing Shofar", "detail": "Exodus 19:16–19 & Rashi: In nature a horn grows weaker as breath runs out, yet at Sinai the Shofar grew stronger and clearer — lifting every listener's heart into stillness and awe."},
            {"x": 53, "y": 62, "icon": "🪄", "label": "Moses at the Sacred Boundary", "detail": "Exodus 19:17: 'Moses brought the people out of the camp toward G-d' — standing calmly at the stone line as faithful guide between heaven's call and humanity's ear."},
            {"x": 78, "y": 74, "icon": "📜", "label": "Every Generation Standing as Eyewitness", "detail": "Kuzari & Talmud Shabbat 88b: Unlike private visions, Sinai took place before an entire nation — elders, parents, and children in clean white linen — answering 'Na'aseh VeNishma.'"},
        ],
        "visual_details": [
            "Billowing deep-indigo storm clouds over Mount Sinai illuminated from within by warm golden-amber dawn fire and natural lightning streaks.",
            "Moses gripping his wooden shepherd's staff beside the marked stone wall at the foot of the mountain.",
            "Multi-generational Israelite families dressed in modest white and ochre linen standing shoulder to shoulder in hushed reverence.",
        ],
        "torah_meaning": "The Ten Commandments begin with 'I am Hashem your G-d' in the singular — because even among millions at Sinai, each individual heard the Torah speaking personally to their own soul.",
        "takeaway": "Every generation stands at Sinai anew whenever we listen deeply and turn timeless values into action.",
    },
    "/art/mishpatim-compassion-cloak-sunset.jpg": {
        "title": "Mishpatim — Returning a Neighbor's Cloak Before Sunset (Compassion in Law)",
        "verse_anchor": "Exodus 22:24–26 · Rambam Hilchot Malveh VeLoveh 3:1",
        "hotspots": [
            {"x": 38, "y": 56, "icon": "🧥", "label": "Warm Wool Cloak Returned With Dignity", "detail": "Exodus 22:25–26: 'If you take your neighbor's garment as a pledge, before sunset you shall surely return it to him — for it is his only covering, in what shall he sleep?'"},
            {"x": 53, "y": 74, "icon": "🕯️", "label": "Humble Home & Flickering Clay Oil Lamp", "detail": "Exodus 22:24 & Rashi: 'Do not act toward him as a harsh creditor' — Jewish civil law places human dignity and family warmth above cold financial leverage."},
            {"x": 91, "y": 28, "icon": "🌇", "label": "Sun Setting Over Judean Olive Hills", "detail": "Rambam explains: the evening deadline ('Ad Bo HaShemesh') turns even a commercial loan into a daily act of empathy and awareness of another person's needs."},
        ],
        "visual_details": [
            "A compassionate bearded lender standing in a limestone village doorway gently handing back a neatly folded cream-and-ochre wool cloak with both hands.",
            "A grateful craftsman beside his modestly veiled wife, young child, and glowing clay oil lamp inside their humble stone home.",
            "A crimson-amber sun sinking below terraced Judean hills framed cleanly through an arched stone opening.",
        ],
        "torah_meaning": "Parashat Mishpatim follows Mount Sinai immediately with everyday civil laws — teaching that holiness is measured by how tenderly we treat our neighbor when money is owed.",
        "takeaway": "Never let what someone owes you eclipse their dignity as a fellow human being.",
    },
    "/art/mishpatim-helping-burdened-donkey.jpg": {
        "title": "Mishpatim — Azov Ta'azov Imo: Helping Unload a Rival's Burdened Donkey",
        "verse_anchor": "Exodus 23:4–5 · Talmud Bava Metzia 32a–b",
        "hotspots": [
            {"x": 34, "y": 64, "icon": "🫏", "label": "Overloaded Donkey & Tza'ar Ba'alei Chayim", "detail": "Exodus 23:5 & Talmud Bava Metzia 32a: Preventing animal suffering (Tza'ar Ba'alei Chayim) is a biblical obligation — when a creature collapses under its load, you stop and relieve it immediately."},
            {"x": 57, "y": 46, "icon": "🤝", "label": "Working Shoulder-to-Shoulder With a Rival", "detail": "Talmud Bava Metzia 32b asks: if a friend and an enemy both need help with their animals at once, whom do you assist first? The enemy — to conquer resentment and turn rivalry into friendship!"},
            {"x": 82, "y": 22, "icon": "🌿", "label": "Sunlit Judean Road & Shared Responsibility", "detail": "Exodus 23:4–5: A Torah community does not walk past trouble with indifference — stepping off the road to lighten another's burden heals both the load and the heart."},
        ],
        "visual_details": [
            "A sturdy gray-brown donkey kneeling on a limestone Judean lane beneath heavy burlap grain sacks and terracotta amphorae.",
            "Two bearded travelers in ochre and indigo tunics leaning together to untie ropes and lift a bulging grain sack side by side in quiet reconciliation.",
            "Terraced olive groves, dry-stone walls, and a sunlit village path winding up toward limestone homes.",
        ],
        "torah_meaning": "The Torah does not wait for warm feelings before commanding kindness — it commands shared action ('surely help along with him'), knowing that working side by side melts animosity.",
        "takeaway": "The fastest way to heal friction with someone is to help carry their heavy load.",
    },
    "/art/terumah-willing-heart-gifts.jpg": {
        "title": "Terumah — Gifts of a Willing Heart: Building a Home for Holiness",
        "verse_anchor": "Exodus 25:1–9 · Tanya Ch. 36 & Midrash Tanchuma",
        "hotspots": [
            {"x": 26, "y": 54, "icon": "💛", "label": "Generous Gifts of a Willing Heart (Nediv Libo)", "detail": "Exodus 25:2 & Rashi: Every person gave freely according to their heart — even the polished copper mirrors of the righteous women were prized above gold by G-d!"},
            {"x": 55, "y": 79, "icon": "🧶", "label": "Tekhelet, Argaman, Crimson Wool & Gemstones", "detail": "Exodus 25:3–7: Fifteen distinct earthly materials — dyed wools, olive oil, spices, metals, and precious stones — elevated together into a dwelling for Divine presence."},
            {"x": 79, "y": 58, "icon": "🪵", "label": "Bezalel & Artisans Shaping Acacia Beams", "detail": "Midrash Bereishit Rabbah: Patriarch Jacob planted acacia saplings in Egypt generations earlier, knowing his children would one day build G-d's Sanctuary in the desert."},
        ],
        "visual_details": [
            "Joyful Israelite families approaching in woven desert robes carrying gold rings, a copper mirror, pure olive oil, and folded white linen.",
            "A sunlit artisan workbench brimming with sky-blue (tekhelet), royal-purple (argaman), and crimson wool skeins, bronze bowls, and gemstones.",
            "Master builder Bezalel and bearded Hebrew craftsmen measuring long golden-brown acacia timber beams beneath a shaded workshop canopy.",
        ],
        "torah_meaning": "'Make Me a Sanctuary and I will dwell within THEM' (Ex 25:8) — not merely within 'it,' teaching that every generous heart becomes a living sanctuary.",
        "takeaway": "Holiness begins whenever you offer your best gifts freely to lift up your community.",
    },
    "/art/terumah-golden-ark-shulchan.jpg": {
        "title": "Terumah — The Golden Ark of the Covenant & Table of Showbread",
        "verse_anchor": "Exodus 25:10–30 · Talmud Yoma 72b & Menachot 96b",
        "hotspots": [
            {"x": 30, "y": 58, "icon": "👑", "label": "Golden Ark & Permanent Carrying Poles", "detail": "Exodus 25:15: 'The poles shall remain in the rings of the Ark; they shall never be removed' — teaching that Torah travels with Israel everywhere, never confined to one building."},
            {"x": 76, "y": 42, "icon": "🍞", "label": "Twelve Loaves of Showbread (Lechem HaPanim)", "detail": "Exodus 25:30 & Talmud Menachot 96b: Two golden racks holding six warm loaves each — twelve loaves for the Twelve Tribes, channeling Divine blessing into daily sustenance."},
            {"x": 53, "y": 24, "icon": "🏛️", "label": "Woven Tekhelet, Argaman & Crimson Tapestries", "detail": "Exodus 26:1: Sky-blue, royal purple, crimson, and twisted white linen draped behind the sacred vessels, weaving heaven and earth into hushed stillness."},
        ],
        "visual_details": [
            "The pure-gold overlaid Ark of the Covenant adorned with its chased golden crown molding (zer zahav) and permanent golden carrying poles.",
            "The Golden Shulchan (Table) displaying twelve freshly baked golden loaves in two symmetrical six-tier racks flanked by two pure-gold frankincense bowls.",
            "Richly draped Mishkan tapestries glowing softly beneath rising ribbons of fragrant incense smoke.",
        ],
        "torah_meaning": "The Talmud notes the Ark was overlaid with gold 'inside and out' (Ex 25:11) — teaching that a true Torah scholar's inner character must match their outer conduct.",
        "takeaway": "Align your inner integrity with your outer actions, and carry sacred wisdom wherever you go.",
    },
    "/art/terumah-seven-branch-menorah.jpg": {
        "title": "Terumah — The Seven-Branched Pure-Gold Menorah (Mikshah Achat)",
        "verse_anchor": "Exodus 25:31–40 · Talmud Menachot 86b & Rashi",
        "hotspots": [
            {"x": 50, "y": 18, "icon": "🕯️", "label": "Seven Pure Olive-Oil Flames (Ner Ma'aravi)", "detail": "Talmud Menachot 86b: The six outer lamps angled inward toward the central shaft, whose western flame burned miraculously as testimony that Divine light dwells within Israel."},
            {"x": 50, "y": 58, "icon": "✨", "label": "Hammered From One Solid Block of Gold (Mikshah)", "detail": "Exodus 25:31–36: Seven distinct branches with almond-blossom cups, knobs, and petals hammered out of one single undivided talent of pure gold — unity in diversity!"},
            {"x": 84, "y": 73, "icon": "🫒", "label": "Three-Stepped Stone, Gold Tongs & Pure Olive Oil", "detail": "Exodus 25:38 & 27:20: Pure hand-pressed olive oil (Shemen Zayit Zach), golden wick tongs (Melkachayim), and ash scoop (Machtah) prepared daily to kindle lasting light."},
        ],
        "visual_details": [
            "Exactly seven steady golden olive-oil flames (three left, one center, three right) casting warm Rembrandt light across the sanctuary.",
            "A solid pure-gold seven-branched Temple Menorah sculpted with almond-blossom cups (gevi'im), knobs (kaftorim), and flowers (perachim) on a stepped base.",
            "A three-stepped stone pedestal holding pure-gold wick tongs, ash scoop, and a sealed cruse of pressed olive oil before deep blue, purple, and crimson curtains.",
        ],
        "torah_meaning": "G-d does not need the Menorah's light — it shines outward through narrow-inside, wide-outside sanctuary windows so Israel can illuminate the entire world.",
        "takeaway": "Seven unique branches from one solid gold block: our different strengths shine brightest in unity.",
    },
    "/art/tetzaveh-pure-olive-oil-ner-tamid.jpg": {
        "title": "Tetzaveh — Pure Pressed Olive Oil for the Perpetual Flame (Ner Tamid)",
        "verse_anchor": "Exodus 27:20–21 · Talmud Menachot 86a & Rashi",
        "hotspots": [
            {"x": 33, "y": 72, "icon": "🫒", "label": "Hand-Pressed Stone Mortar (Katit LaMaor)", "detail": "Exodus 27:20 & Rashi: Olives were gently pounded in a stone mortar rather than crushed under heavy millstones so only pure, crystal-clear first-drop oil rose for the Menorah."},
            {"x": 55, "y": 67, "icon": "🏺", "label": "First-Drop Pure Olive Oil (Shemen Zayit Zach)", "detail": "Talmud Menachot 53b: Like the olive that yields its finest light only when pressed, Israel discovers its purest resilience and spiritual clarity through life's pressures."},
            {"x": 80, "y": 42, "icon": "🕯️", "label": "Perpetual Seven-Branched Flame (Ner Tamid)", "detail": "Exodus 27:20: 'To kindle a continual lamp' — Aaron kindled the flame 'until it ascends on its own,' teaching every leader to empower others to shine independently."},
        ],
        "visual_details": [
            "Two modest biblical artisans in a sunlit dawn stone courtyard gently pounding hand-picked green olives in a carved stone mortar with a stone pestle.",
            "Luminous golden first-drop olive oil streaming delicately through fine woven linen into an earthenware cruse flanked by sealed clay jugs and olive bowls.",
            "Parted tekhelet and argaman sanctuary curtains revealing the warm glow of the authentic seven-branched Temple Menorah burning steadily inside the Mishkan.",
        ],
        "torah_meaning": "Parashat Tetzaveh is the only Torah portion from Exodus onward without Moses's name — opening with 'V'atah Tetzaveh' ('And YOU shall command'), connecting Moshe directly to eternal light.",
        "takeaway": "Gentle, patient care brings out our purest light — and true leadership helps others shine on their own.",
    },
    "/art/tetzaveh-choshen-breastplate-vestments.jpg": {
        "title": "Tetzaveh — The Choshen of Twelve Gemstones & Robe of Tekhelet",
        "verse_anchor": "Exodus 28:15–35 · Talmud Zevachim 88b & Rashi",
        "hotspots": [
            {"x": 36, "y": 54, "icon": "💎", "label": "Twelve Tribal Gemstones (Choshen Mishpat)", "detail": "Exodus 28:17–21 & 29: Four neat rows of three luminous gemstones — Aaron carried all Twelve Tribes directly over his heart whenever entering the sanctuary, leaving no soul behind."},
            {"x": 41, "y": 85, "icon": "👑", "label": "Golden Tzitz & White Linen Turban (Mitznefet)", "detail": "Exodus 28:36–39 & Talmud Zevachim 88b: The pure-gold Tzitz forehead plate and folded white linen Mitznefet crowned the High Priest with humility, consecration, and dignity."},
            {"x": 77, "y": 79, "icon": "🔔", "label": "Robe of Tekhelet With Bells & Pomegranates", "detail": "Exodus 28:33–34: Alternating golden bells and woven pomegranates (Pa'amon veRimon) hemmed the sky-blue Me'il — teaching derech eretz (courtesy): announce your arrival with respect and warmth."},
        ],
        "visual_details": [
            "The woven Choshen Mishpat displaying exactly twelve distinct cabochon gemstones in a symmetrical 4×3 grid linked by braided golden chains to two shoulder onyx stones on the Efod.",
            "The polished golden Tzitz headband embossed with delicate botanical filigree resting beside the folded white linen Mitznefet turban in warm gallery light.",
            "The sky-blue woven wool Me'il robe hung on a timber stand, edged with alternating hammered golden bells and blue, purple, and crimson woven pomegranates.",
        ],
        "torah_meaning": "The Torah calls the High Priest's vestments 'for honor and for splendor' (Ex 28:2) — Talmud Zevachim 88b teaches every garment atoned for a distinct human flaw, turning dignity into service.",
        "takeaway": "Carry every member of your community over your heart, and enter every room with courtesy and grace.",
    },
    "/art/tetzaveh-golden-incense-altar-ketoret.jpg": {
        "title": "Tetzaveh — The Golden Incense Altar (Mizbeach HaKetoret)",
        "verse_anchor": "Exodus 30:1–10 · Talmud Keritot 6b & Zohar",
        "hotspots": [
            {"x": 50, "y": 31, "icon": "🌫️", "label": "Ascending Pillar of Ketoret Incense", "detail": "Exodus 30:7–8: Offered morning and afternoon as the Menorah was tended — the word Ketoret (binding) symbolizes heartfelt prayer rising straight to Heaven and uniting Creator and creation."},
            {"x": 46, "y": 58, "icon": "✨", "label": "Golden Crown (Zer Zahav), Horns & Carrying Poles", "detail": "Exodus 30:3–5: Overlaid in pure gold with a decorative crown rim (the Crown of Priesthood), four corner horns, and acacia-gold poles ready to travel wherever Israel journeys."},
            {"x": 81, "y": 79, "icon": "🌿", "label": "Eleven Aromatic Spices (Unity of Every Soul)", "detail": "Talmud Keritot 6b: Even bitter galbanum (chelbenah) was indispensable among the eleven spices — teaching that a community's prayer is incomplete unless every single Jew is included."},
        ],
        "visual_details": [
            "The upright square Golden Incense Altar (1×1×2 cubits) with pure-gold crown molding, four corner horns, botanical relief panels, and parallel golden carrying poles.",
            "A glowing shallow firepan sending a graceful silver-gold column of fragrant Ketoret smoke upward through a diagonal beam of warm twilight light.",
            "A carved stone side-stand holding golden bowls of frankincense tears, myrrh, and cinnamon bark beside a golden censer spoon before deep tekhelet and argaman curtains.",
        ],
        "torah_meaning": "While the outer bronze altar stood in the courtyard, the small Golden Incense Altar stood inside the hushed sanctuary — teaching that quiet, unseen devotion holds the sweetest fragrance.",
        "takeaway": "True community unity, like the eleven spices of the Ketoret, welcomes every unique soul to the table.",
    },
    "/art/ki-tisa-half-shekel-equal-unity.jpg": {
        "title": "Ki Tisa — Machatzit HaShekel: The Silver Half-Shekel & Equal Dignity",
        "verse_anchor": "Exodus 30:11–16 · Talmud Megillah 13b & Chassidus",
        "hotspots": [
            {"x": 31, "y": 42, "icon": "🤝", "label": "Rich & Poor Giving Equally", "detail": "Exodus 30:15: 'The rich shall not give more, and the poor shall not give less' — before Heaven, every single Jew holds equal worth and an irreplaceable share in the community."},
            {"x": 48, "y": 76, "icon": "🪙", "label": "Silver Half-Shekels (Machatzit HaShekel)", "detail": "Why only a HALF-shekel? To teach that no individual is complete alone — only when joined with a fellow Jew do two halves form a whole Sanctuary."},
            {"x": 57, "y": 57, "icon": "⚖️", "label": "Balance Scales & Foundation Sockets (Adanim)", "detail": "Exodus 30:16 & 38:27: The half-shekels were melted into the silver sockets anchoring the Mishkan's walls — proving community equality is the literal foundation of holiness."},
        ],
        "visual_details": [
            "A wealthy elder in embroidered burgundy robes and a humble shepherd in coarse wool standing side by side, each dropping one identical silver coin.",
            "A burnished bronze basin shimmering with identical silver half-shekels on an acacia census table.",
            "A white-linen Levite balancing brass hanging scales against stone weights beneath woven Mishkan curtains and Sinai cliffs.",
        ],
        "torah_meaning": "The Torah commands 'When you lift the head (Ki Tisa) of the children of Israel' — counting people through their giving rather than raw numbers uplifts every soul.",
        "takeaway": "Each of us is a half-shekel: we become truly whole when we link arms with our community.",
    },
    "/art/ki-tisa-copper-laver-mirrors.jpg": {
        "title": "Ki Tisa — The Bronze Laver (Kiyor) & Righteous Women's Mirrors",
        "verse_anchor": "Exodus 30:17–21 · Exodus 38:8 & Rashi",
        "hotspots": [
            {"x": 42, "y": 36, "icon": "💧", "label": "Shimmering Waters of the Copper Laver (Kiyor)", "detail": "Exodus 30:18–21: Positioned between the Tent of Meeting and the Altar — Kohanim washed hands and feet before every service, symbolizing inner purity and fresh intention."},
            {"x": 25, "y": 64, "icon": "🌊", "label": "Living Streams for Purification & Renewal", "detail": "Talmud Zevachim 22a: Flowing water from the Kiyor prepared the priests to enter sacred service with humility, gratitude, and clean hands."},
            {"x": 80, "y": 66, "icon": "🪞", "label": "Copper Mirrors of the Righteous Women (Mar'ot)", "detail": "Rashi (Ex 38:8): Moses initially hesitated to accept vanity mirrors, until G-d declared: 'Accept them! They are dearer to Me than all else — through them, Israel's women preserved love and built generations in Egypt!'"},
        ],
        "visual_details": [
            "The burnished hammered copper Laver (Kiyor) standing on its octagonal pedestal, brimming with sunlit turquoise-clear water.",
            "Dual delicate spouts pouring glistening streams of water into a carved stone courtyard catch-basin.",
            "Three antique hand-held burnished copper mirrors resting respectfully on folded linen over an acacia bench beside Mishkan hangings.",
        ],
        "torah_meaning": "G-d treasured the women's copper mirrors above gold and silver because they nurtured family love and hope even during bitter slavery — turning ordinary devotion into the sanctuary's vessel of peace.",
        "takeaway": "Nothing used with love to uplift family and build peace is ever mundane — Heaven treasures it most.",
    },
    "/art/ki-tisa-second-tablets-thirteen-attributes.jpg": {
        "title": "Ki Tisa — The Second Tablets (Luchot Sheniyot) & Dawn of Forgiveness",
        "verse_anchor": "Exodus 34:1–29 · Talmud Rosh Hashanah 17b & Yom Kippur",
        "hotspots": [
            {"x": 46, "y": 56, "icon": "📜", "label": "Two Freshly Hewn Sapphire Tablets (Luchot Sheniyot)", "detail": "Exodus 34:1 & Rashi: After the first Tablets shattered, G-d told Moses 'Carve for yourself two stone tablets like the first' — proving brokenness is never the end of the story."},
            {"x": 63, "y": 25, "icon": "🌅", "label": "Cleft of Sinai & Thirteen Attributes of Mercy", "detail": "Exodus 34:6–7 & Talmud Rosh Hashanah 17b: G-d wrapped Himself as a prayer leader and taught Moses the Thirteen Attributes of Mercy — an eternal covenant that sincere repentance always opens Heaven's gates."},
            {"x": 87, "y": 79, "icon": "🕊️", "label": "Israel's Camp Awakening to Yom Kippur Dawn", "detail": "On the 10th of Tishrei (the very first Yom Kippur), Moses descended Sinai with complete forgiveness and the Second Tablets — accompanied by the joyful richness of the Oral Torah."},
        ],
        "visual_details": [
            "Moses walking calmly along the rocky Sinai mountain trail cradling two smooth, freshly carved pale-sapphire stone tablets.",
            "Dramatic rose-gold sunrise beams pouring through parting dawn clouds and the rocky cleft of Mount Sinai.",
            "Far below in the sunlit wilderness valley, the peaceful tents of Israel awaiting reconciliation and a new beginning.",
        ],
        "torah_meaning": "Chassidus notes that the Second Tablets — carved by human hands after failure and teshuvah — endured unbroken forever, teaching that repair and return reach even higher than untouched perfection.",
        "takeaway": "No mistake is final: sincere teshuvah turns brokenness into a stronger, enduring covenant.",
    },
    "/art/vayakhel-wise-hearted-artisans-weaving.jpg": {
        "title": "Vayakhel — Wise-Hearted Artisans & Women Weaving the Mishkan",
        "verse_anchor": "Exodus 35:25–36:7 · Rashi & Talmud Shabbat 74b",
        "hotspots": [
            {"x": 18, "y": 56, "icon": "🧵", "label": "Wise-Hearted Women Weaving Tekhelet (Chachmat Lev)", "detail": "Exodus 35:25–26: Every wise-hearted woman spun and wove sky-blue, royal purple, crimson, and fine linen by hand — transforming everyday craft into an act of sacred devotion."},
            {"x": 63, "y": 80, "icon": "✨", "label": "Overflowing Gifts — 'Enough, Bring No More!' (Dayam)", "detail": "Exodus 36:5–7: Morning after morning the people brought so generously that Bezalel told Moses 'The people are bringing far more than enough!' — the only fundraising campaign in history halted for too much giving!"},
            {"x": 77, "y": 42, "icon": "🛠️", "label": "Bezalel & Oholiab — Wisdom, Understanding & Craft", "detail": "Exodus 35:30–35: Bezalel (Tribe of Judah, royal prominence) partnered with Oholiab (Tribe of Dan, the humblest tribe) — proving great sanctuaries are built when leadership unites every walk of life."},
        ],
        "visual_details": [
            "Two modest wise-hearted Israelite women spinning and weaving sky-blue tekhelet, royal purple argaman, crimson, and gold thread on an upright wooden loom.",
            "Woven baskets of vibrant dyed wool and a carved cedar chest brimming over with gleaming gold vessels, silver bowls, and uncut gemstones.",
            "Master craftsmen Bezalel and Oholiab inspecting a chased golden clasp and measuring freshly planed acacia beams on their workshop table.",
        ],
        "torah_meaning": "Parashat Vayakhel places the laws of Shabbat immediately BEFORE building the Mishkan — teaching that even building G-d's home pauses for Shabbat, because sacred time comes before sacred space.",
        "takeaway": "When a community gives with a whole heart and unites every talent, there is always more than enough.",
    },
    "/art/pekudei-mishkan-accounting-moses-blessing.jpg": {
        "title": "Pekudei — Transparent Accounting (Eleh Pekudei) & Moses's Blessing",
        "verse_anchor": "Exodus 38:21–39:43 · Midrash Tanchuma & Psalm 90:17",
        "hotspots": [
            {"x": 25, "y": 56, "icon": "📜", "label": "Itamar's Public Accounting Scroll (Eleh Pekudei)", "detail": "Exodus 38:21 & Midrash Tanchuma: Even though Moses was the most trusted prophet in history, he ordered a complete, public line-by-line audit of every ounce of gold, silver, and copper — setting the eternal Jewish standard for communal transparency."},
            {"x": 26, "y": 77, "icon": "🪙", "label": "Silver Foundation Sockets (Adanim) & Gold Clasps", "detail": "Exodus 38:27: One hundred massive silver sockets forged from every Jew's equal half-shekel anchored the entire Sanctuary walls — proving integrity and accountability hold up the House of G-d."},
            {"x": 66, "y": 46, "icon": "🙌", "label": "Moses Blessing the Builders (Vayivarech Otam Moshe)", "detail": "Exodus 39:43 & Rashi: Seeing all their faithful craftsmanship completed, Moses blessed the entire people: 'May it be G-d's will that the Shechinah rest in the work of your hands!' (Psalm 90:17)."},
        ],
        "visual_details": [
            "Itamar the Levite treasurer holding an open uninscribed accounting parchment scroll before the gilded acacia walls of the completed Mishkan.",
            "Rows of gleaming hammered silver foundation sockets (adanim), golden clasps, and burnished bronze vessels laid out openly on a courtyard table.",
            "Moses extending both hands in heartfelt blessing over the humble Hebrew builders and young apprentice gathered before him.",
        ],
        "torah_meaning": "Why does the Torah devote an entire closing portion to an itemized financial ledger? Because in Judaism, honest stewardship of community funds is just as holy as prayer and sacrifice.",
        "takeaway": "Radical integrity and transparency invite Heaven's blessing to rest upon everything your hands build.",
    },
    "/art/pekudei-cloud-of-glory-mishkan-completion.jpg": {
        "title": "Pekudei — The Cloud of Glory Fills the Mishkan (Chazak, Chazak!)",
        "verse_anchor": "Exodus 40:34–38 · Ramban & Completing Sefer Shemot",
        "hotspots": [
            {"x": 44, "y": 31, "icon": "☁️", "label": "Pillar of Cloud by Day & Fire by Night (Anan Hashem)", "detail": "Exodus 40:38: 'For the Cloud of the Lord was upon the Tabernacle by day, and fire was in it by night, before the eyes of the entire House of Israel throughout all their journeys.'"},
            {"x": 46, "y": 67, "icon": "🏛️", "label": "The Completed Mishkan Courtyard & Sanctuary", "detail": "Exodus 40:17 & 34: Erected on Rosh Chodesh Nisan, the outer altar, copper laver, and sanctuary tent stood complete — transforming the Book of Exile (Shemot) into the Book of Divine Indwelling."},
            {"x": 82, "y": 79, "icon": "🏕️", "label": "Twelve Tribes Encamped in Peace (Chazak!)", "detail": "Ramban: Exodus begins with Israel enslaved in Egypt and ends with G-d's Presence dwelling peacefully in their midst — as we proclaim together: Chazak, Chazak, VeNitchazek ('Be strong, be strong, and let us be strengthened!')."},
        ],
        "visual_details": [
            "A majestic pillar of luminous white cloud warmed from within by twilight amber fire ascending straight from the completed Mishkan into the dusk sky.",
            "Exact courtyard layout enclosed by white linen hangings: eastern woven gate, bronze altar, copper laver, and the golden-glowing Sanctuary Tent.",
            "Concentric rows of peaceful Israelite family tents glowing softly with evening hearth lanterns beneath the Sinai mountain ridges.",
        ],
        "torah_meaning": "The Book of Exodus is not complete when Israel merely leaves Egypt — true redemption is achieved only when a free people build a sanctuary of kindness, honesty, and holiness where G-d dwells among them.",
        "takeaway": "Freedom finds its highest purpose when we build a dwelling of light and peace for everyone around us. Chazak, Chazak, VeNitchazek!",
    },
    "/art/vayikra-humble-call-ohel-moed.jpg": {
        "title": "Vayikra — The Affectionate Call From the Tent of Meeting",
        "verse_anchor": "Leviticus 1:1 · Rashi & Baal HaTurim (Small Aleph)",
        "hotspots": [
            {"x": 36, "y": 42, "icon": "🙏", "label": "Moses Waiting Humbly Outside (Derech Eretz)", "detail": "Rashi (Lev 1:1): Even after Moses erected the entire Mishkan, he paused respectfully outside the curtain and did not step inside until G-d lovingly called him by name."},
            {"x": 69, "y": 50, "icon": "🏛️", "label": "Parted Entrance of the Tent of Meeting (Ohel Moed)", "detail": "Leviticus 1:1: Every Divine communication in the Sanctuary began with 'Vayikra' — an affectionate expression of closeness and invitation, never harsh command."},
            {"x": 58, "y": 79, "icon": "✨", "label": "The Small Aleph of Humility (Aleph Ze'ira)", "detail": "Baal HaTurim: In every Torah scroll, the final Aleph of Vayikra is written smaller — Moses wanted to omit it out of humility, teaching that true greatness always wears modesty."},
        ],
        "visual_details": [
            "Moses standing peacefully with folded hands outside the threshold of the Tent of Meeting, listening with quiet humility.",
            "Heavy woven tekhelet, argaman, and crimson sanctuary curtains parted between gilded acacia timber pillars.",
            "Warm natural morning light pouring gently across the courtyard stones beneath rose-gold Sinai cliffs.",
        ],
        "torah_meaning": "The Hebrew word Korban ('offering') comes from the root Karov — 'to draw close.' Sefer Vayikra is the manual of drawing close to Heaven through humility, courtesy, and devotion.",
        "takeaway": "True greatness waits politely at the threshold — humility opens every door to sacred closeness.",
    },
    "/art/vayikra-humble-minchah-flour-offering.jpg": {
        "title": "Vayikra — The Poor Person's Flour Offering (Minchah) & Salt",
        "verse_anchor": "Leviticus 2:1–13 · Talmud Menachot 104b",
        "hotspots": [
            {"x": 46, "y": 76, "icon": "🌾", "label": "Humble Bowl of Fine Flour (Nefesh Ki Takriv)", "detail": "Leviticus 2:1 & Talmud Menachot 104b: Only for the inexpensive flour offering does the Torah say 'When a SOUL (Nefesh) brings an offering' — because to a poor person, sharing even a handful of flour is like offering their very soul!"},
            {"x": 62, "y": 85, "icon": "🧂", "label": "Olive Oil, Frankincense & Covenant of Salt (Brit Melach)", "detail": "Leviticus 2:13: 'On all your offerings you shall offer salt' — salt never spoils, symbolizing an enduring, incorruptible covenant of loyalty and why we still dip our Shabbat challah in salt today."},
            {"x": 73, "y": 38, "icon": "🤲", "label": "Kohen Receiving With Warmth & Equal Honor", "detail": "Talmud Menachot 110a: Whether one brings much or brings little, both are equally beloved before Heaven as long as the heart is directed toward G-d."},
        ],
        "visual_details": [
            "An elderly humble Israelite villager gently placing a terracotta bowl of snowy-white fine wheat flour (solet) on a courtyard acacia table.",
            "A vial of luminous golden olive oil, fragrant frankincense resin tears, and a dish of sparkling white sea salt resting beside the flour.",
            "A kind white-linen Kohen leaning forward with open palms and warm reverence to receive the humble gift.",
        ],
        "torah_meaning": "Heaven never evaluates a gift by its monetary size — a sincere handful of flour given with love outweighs the grandest display given without heart.",
        "takeaway": "Never underestimate a modest act of kindness: Heaven measures the sincerity of the heart, not the price tag.",
    },
    "/art/vayikra-children-learning-torat-kohanim.jpg": {
        "title": "Vayikra — 'Let the Pure Study Purity': Children & Sweet Honey",
        "verse_anchor": "Midrash Vayikra Rabbah 7:3 · Psalm 19:11",
        "hotspots": [
            {"x": 32, "y": 38, "icon": "📖", "label": "Gentle Melamed Passing Down Mesorah", "detail": "For two millennia, Jewish teachers have gently guided young children's very first Torah lessons with love, warmth, and patience — ensuring every child feels cherished in the Beit Midrash."},
            {"x": 53, "y": 50, "icon": "🧒", "label": "Children Starting With Sefer Vayikra", "detail": "Midrash Vayikra Rabbah 7:3: Why do we start young children with Leviticus rather than Genesis? Because children are pure and the Sanctuary offerings teach purity — 'Let the pure come and study the laws of purity!'"},
            {"x": 73, "y": 84, "icon": "🍯", "label": "Golden Honey & Sweet Cakes (Psalm 19:11)", "detail": "Traditional Jewish custom places a drop of honey on a child's first learning day — so the lifelong memory of Torah study is forever 'sweeter than honey and the drippings of the honeycomb.'"},
        ],
        "visual_details": [
            "A gentle elderly bearded Melamed guiding a wooden reading pointer across a clean ivory parchment scroll on dark velvet.",
            "Three joyful young Jewish boys in modest linen tunics and kippot smiling eagerly together in sunlit Rembrandt warmth.",
            "A small ceramic bowl of golden honey with a wooden dipper, sweet round honey-cakes, and a softly glowing brass oil lamp.",
        ],
        "torah_meaning": "Even when the physical Temple no longer stands, the Talmud teaches that the pure breath of young children learning Torah sustains the entire world and rebuilds the Sanctuary in every generation.",
        "takeaway": "Make learning warm, joyful, and sweet as honey — every child's curiosity keeps the Sanctuary alive.",
    },
    "/art/tzav-perpetual-fire-esh-tamid.jpg": {
        "title": "Tzav — Esh Tamid: The Perpetual Fire & Humble Morning Service",
        "verse_anchor": "Leviticus 6:1–6 · Talmud Yoma 21b & Chassidus",
        "hotspots": [
            {"x": 41, "y": 35, "icon": "🔥", "label": "Esh Tamid — The Perpetual Flame (Lev 6:6)", "detail": "Leviticus 6:6: 'A continual fire shall burn upon the altar; it shall never go out' — even though fire descended from Heaven, the Torah commands human beings to add wood daily, pairing Divine inspiration with steady personal effort."},
            {"x": 53, "y": 64, "icon": "🏛️", "label": "Gentle Ascending Altar Ramp (Kevesh)", "detail": "Exodus 20:23: The Altar was approached via a smooth bronze ramp rather than stairs, honoring modesty, reverence, and unhurried presence before Heaven."},
            {"x": 77, "y": 62, "icon": "🕊️", "label": "Barefoot Kohen Clearing Ashes (Terumat HaDeshen)", "detail": "Leviticus 6:3: Wearing crisp white linen and standing barefoot on holy ground, the Kohen began every single day before dawn by gently lifting ashes — proving even the humblest maintenance chore is exalted service."},
        ],
        "visual_details": [
            "A steady golden cedar-wood flame (Esh Tamid) burning cleanly atop the square hammered bronze courtyard Altar with four corner horns.",
            "The broad, smooth bronze ascending ramp (Kevesh) glowing in amber firelight under a starry pre-dawn Sinai sky.",
            "A barefoot bearded Kohen in pure white linen respectfully lifting white wood-ash with a hammered copper shovel beside white courtyard hangings.",
        ],
        "torah_meaning": "Chassidus teaches that every Jewish heart is an altar: even on cold or quiet mornings, adding one small mitzvah keeps the Esh Tamid — our inner fire of purpose and warmth — glowing forever.",
        "takeaway": "Great spiritual life isn't built only on rare fireworks — it is sustained by humble, faithful daily tending.",
    },
    "/art/tzav-todah-thanksgiving-forty-loaves.jpg": {
        "title": "Tzav — Korban Todah: The Thanksgiving Feast of Forty Loaves",
        "verse_anchor": "Leviticus 7:11–15 · Midrash Vayikra Rabbah 9:7",
        "hotspots": [
            {"x": 30, "y": 38, "icon": "🥂", "label": "Raising the Cup of Gratitude (Birkat HaGomel)", "detail": "Psalm 107 & Talmud Berachot 54b: Four people brought a Korban Todah — travelers who crossed sea or desert, those healed from illness, or those freed from danger — our timeless origin of Birkat HaGomel."},
            {"x": 51, "y": 75, "icon": "🍞", "label": "Forty Loaves — Leavened Breads & Unleavened Wafers", "detail": "Leviticus 7:12–15: Why did the Thanksgiving Offering require FORTY loaves that had to be finished by midnight? Because no single family could eat them alone — forcing gratitude to become a public feast!"},
            {"x": 71, "y": 62, "icon": "🤝", "label": "Sharing Joy With Neighbors & Guests", "detail": "Midrash Vayikra Rabbah 9:7: 'In the World to Come, all other offerings will cease, yet the Thanksgiving Offering (Todah) and songs of gratitude will endure forever!'"},
        ],
        "visual_details": [
            "A smiling father standing beside sunlit Jerusalem limestone arches, raising a modest cup in heartfelt blessing and gratitude.",
            "A long wooden courtyard table brimming with woven baskets of golden leavened loaves and stacked crisp olive-oil matzah wafers alongside pomegranates and figs.",
            "A joyful mother passing a full basket of warm bread directly to an elderly neighbor as children and friends celebrate together at golden hour.",
        ],
        "torah_meaning": "The Hebrew word 'Yehudi' (Jew) comes from the exact same root as 'Todah' (gratitude). Real thankfulness overflows the table until neighbors, friends, and strangers are lifted up too.",
        "takeaway": "Gratitude is meant to be shared: when blessings arrive, set a wider table and invite others in.",
    },
    "/art/purim-megillah-mishloach-manot-joy.jpg": {
        "title": "Purim — The Four Mitzvot: Megillah, Mishloach Manot & Matanot LaEvyonim",
        "verse_anchor": "Esther 9:22 · Rambam Hilchot Megillah 2:17",
        "hotspots": [
            {"x": 36, "y": 68, "icon": "📜", "label": "Single-Roller Megillat Esther (Mikra Megillah)", "detail": "Esther 9:20–22: Mounted on a single wooden roller like a royal letter (Iggeret) — though G-d's Name never appears once in Megillat Esther, His hidden hand orchestrates every 'coincidence' into salvation (V'Nahafoch Hu!)."},
            {"x": 61, "y": 42, "icon": "🧺", "label": "Mishloach Manot, Hamantaschen & Festive Wine", "detail": "Esther 9:22: Sending baskets of delicious foods to friends directly counters Haman's charge that Israel was 'scattered and divided' — proving Jewish unity and friendship are invincible."},
            {"x": 70, "y": 82, "icon": "🪙", "label": "Matanot LaEvyonim (Gifts to the Poor) & Gragger", "detail": "Rambam (Hilchot Megillah 2:17): Better to spend more on gifts to the poor than on one's own banquet — 'for there is no greater or more glorious joy than gladdening the hearts of the poor, widows, and strangers!'"},
        ],
        "visual_details": [
            "An open uninscribed ivory parchment Megillat Esther scroll with delicate golden floral borders mounted on a traditional single carved wooden roller.",
            "A braided wicker Mishloach Manot basket lined in royal blue overflowing with triangular poppy-seed and fruit-jam Hamantaschen, figs, pomegranates, and almonds beside crimson wine and a silver goblet.",
            "A burgundy velvet charity pouch spilling gleaming silver coins (Matanot LaEvyonim) beside an antique carved wooden Purim gragger beneath twin brass candlesticks.",
        ],
        "torah_meaning": "Purim celebrates 'V'Nahafoch Hu' — everything turning upside-down for the good. Even when Divine light feels hidden behind ordinary politics and history, courage, unity, and generosity turn sorrow into everlasting joy.",
        "takeaway": "True Purim joy shines brightest when we strengthen friendships and make sure nobody in need is forgotten.",
    },
    "/art/shemini-aaron-moses-blessing-israel.jpg": {
        "title": "Shemini — The Eighth Day: Aaron & Moses Blessing Israel",
        "verse_anchor": "Leviticus 9:22–23 · Rashi & Midrash Sifra",
        "hotspots": [
            {"x": 29, "y": 35, "icon": "🙌", "label": "Aaron Raising Both Hands (Birkat Kohanim)", "detail": "Leviticus 9:22 & Rashi: Completing the inaugural service of the Eighth Day, Aaron lifted his hands over the entire nation and blessed them with the timeless Priestly Blessing: 'May the Lord bless you and guard you!'"},
            {"x": 43, "y": 42, "icon": "🤝", "label": "Moses & Aaron Blessing Together in Unity", "detail": "Leviticus 9:23: Moses and Aaron entered the Tent of Meeting together and emerged side by side to bless Israel — teaching that humble partnership in leadership invites the Shechinah to dwell among the people."},
            {"x": 73, "y": 67, "icon": "👨‍👩‍👧‍👦", "label": "Israel Rejoicing on the Eighth Day (Yom HaShemini)", "detail": "Midrash Sifra: Seven represents the complete cycle of nature; Eight (Shemini) represents rising above nature into enduring holiness — celebrated together by men, women, and children on Rosh Chodesh Nisan."},
        ],
        "visual_details": [
            "Aaron the High Priest dressed in his sky-blue Me'il with bells and pomegranates, woven Efod, twelve-stone Choshen, white turban, and blank gold Tzitz lifting both hands in Birkat Kohanim.",
            "Moses standing humbly beside his brother Aaron with his shepherd's staff beneath gilded acacia pillars and tekhelet, argaman, and crimson Mishkan curtains.",
            "Multigenerational Israelite families gathered attentively in warm golden morning sunlight under the Sinai cliffs.",
        ],
        "torah_meaning": "Rashi teaches that the Divine Presence finally rested upon the Mishkan only when Moses and Aaron prayed and blessed the people together — proving unity is the vessel that holds blessing.",
        "takeaway": "When leaders lift others up together in humility and love, blessing overflows to the entire community.",
    },
    "/art/shemini-kosher-table-holiness-daily-life.jpg": {
        "title": "Shemini — Kashrut & Sanctifying Daily Life: Every Table an Altar",
        "verse_anchor": "Leviticus 11:9 & 11:44 · Talmud Chagigah 27a",
        "hotspots": [
            {"x": 21, "y": 67, "icon": "🏺", "label": "Two-Handled Copper Netilat Yadayim Cup & Towel", "detail": "Talmud Chagigah 27a: Since the Temple's Altar no longer stands, a Jewish home's dining table takes its place — washing hands before bread turns every ordinary meal into sacred service."},
            {"x": 51, "y": 65, "icon": "🐟", "label": "Gleaming Fins & Scales (Snapir veKaskeset · Lev 11:9)", "detail": "Leviticus 11:9 & Chassidus: Fins propel a fish forward against the current; scales shield it from harm — teaching us to move boldly in the world while keeping our spiritual integrity protected."},
            {"x": 80, "y": 73, "icon": "🍞", "label": "Braided Bread, Sea Salt & Seven Species", "detail": "Leviticus 11:44: 'Sanctify yourselves and be holy' — Judaism doesn't ask us to flee physical enjoyment, but to elevate food, gratitude, and hospitality into holiness."},
        ],
        "visual_details": [
            "A hammered two-handled copper Netilat Yadayim washing cup resting beside an embroidered white linen towel and clear water carafe in sunlit morning rays.",
            "A whole gleaming silver Kosher fish displaying unmistakable overlapping scales and fins on a blue-and-white ceramic platter garnished with lemons and herbs.",
            "A golden braided bread loaf on olive wood beside sparkling white sea salt, ruby pomegranates, golden grapes, and amber olive oil.",
        ],
        "torah_meaning": "Kashrut trains daily mindfulness: before even a single bite, we pause to ask where our nourishment comes from, bless the Creator, and share our table generously.",
        "takeaway": "Like fins and scales, carry forward momentum paired with strong values — and make every table a sanctuary.",
    },
    "/art/tazria-brit-milah-joyful-welcome.jpg": {
        "title": "Tazria — Welcoming New Life: The Eighth-Day Covenant (Brit Milah)",
        "verse_anchor": "Leviticus 12:3 · Midrash Tanchuma & Talmud Shabbat 130a",
        "hotspots": [
            {"x": 49, "y": 64, "icon": "👶", "label": "Newborn & Grandfather (Sandak) on Chair of Elijah", "detail": "Leviticus 12:3: Welcoming a newborn on the eighth day into the eternal Covenant of Abraham — bridging grandparents, parents, and children in one unbroken chain across 3,800 years."},
            {"x": 34, "y": 42, "icon": "👨‍👩‍👦", "label": "Joyful Parents Celebrating the Gift of New Life", "detail": "Midrash Tanchuma (Tazria 5): Every newborn enters the world as a partner with Heaven in perfecting creation — met with tears of joy, blessing, and communal embrace."},
            {"x": 73, "y": 56, "icon": "🍷", "label": "Kiddush Goblet, Candlelight & Myrtle — 'Torah, Chuppah & Good Deeds'", "detail": "Over a brimming cup of wine and warm candlelight, the entire community proclaims the timeless blessing: 'Just as this child has entered the Covenant, may he enter Torah, Chuppah (marriage), and a life of good deeds!'"},
        ],
        "visual_details": [
            "A beaming elderly grandfather (Sandak) wrapped in a traditional white Tallit seated in a carved walnut Chair of Elijah, cradling a peacefully sleeping swaddled newborn.",
            "The smiling modest mother and proud father leaning tenderly beside the baby in golden Jerusalem synagogue sunlight.",
            "A family elder raising a chased silver Kiddush cup beside glowing twin brass candlesticks and fresh green myrtle on crimson velvet.",
        ],
        "torah_meaning": "Talmud Shabbat 130a marvels that every mitzvah Israel accepted with joy — above all welcoming new life into the Covenant — is still celebrated with boundless warmth in every generation.",
        "takeaway": "Every new life is a sacred promise: surround the next generation with love, blessing, and community.",
    },
    "/art/metzora-guarding-speech-clean-words.jpg": {
        "title": "Metzora — Shmirat HaLashon: Guarding Speech, Songbird & Hyssop",
        "verse_anchor": "Leviticus 14:1–7 · Rashi & Talmud Arachin 15b",
        "hotspots": [
            {"x": 55, "y": 20, "icon": "🕊️", "label": "Songbird Set Free (Shmirat HaLashon — Pure Speech)", "detail": "Talmud Arachin 15b & Rashi: Metzora hints at 'Motzi Shem Ra' (harmful gossip). Just as a songbird chirps freely, our words fly out and can never be taken back — healing begins when we use our voice only to lift others up!"},
            {"x": 55, "y": 76, "icon": "🌿", "label": "Tall Cedar, Humble Hyssop & Crimson Wool (Lev 14:4)", "detail": "Rashi (Lev 14:4): Why pair the tallest tree (cedar) with the humblest low plant (hyssop)? Because arrogant pride fuels careless speech; lowering ourselves like humble hyssop restores inner peace and harmony."},
            {"x": 77, "y": 76, "icon": "💧", "label": "Vessel of Living Spring Water (Mayim Chayim)", "detail": "Leviticus 14:5–6: Clear flowing spring water symbolizes spiritual renewal — reminding us that honest humility and kind speech wash away past division and open a clean fresh chapter."},
        ],
        "visual_details": [
            "A gentle elderly Jewish sage lifting open palms in a sunlit Judean stone courtyard as a white songbird soars freely into the golden sky.",
            "A green cedar branch laid beside a humble low hyssop sprig bound with crimson wool on a carved stone garden bench.",
            "A simple terracotta bowl brimming with shimmering spring water beside a sparkling stone courtyard fountain and olive trees.",
        ],
        "torah_meaning": "The Chofetz Chaim taught that guarding one's tongue (Shmirat HaLashon) is the cornerstone of peace — every single kind, truthful word builds a home for the Shechinah.",
        "takeaway": "Let humility soften pride and let your words fly free only to heal, encourage, and unite.",
    },
    "/art/achrei-mot-yom-kippur-white-linen-ketoret.jpg": {
        "title": "Achrei Mot — Yom Kippur Service: Pure White Linen (Bigdei Lavan)",
        "verse_anchor": "Leviticus 16:4 & 16:12–13 · Talmud Rosh Hashanah 26a",
        "hotspots": [
            {"x": 31, "y": 45, "icon": "🤍", "label": "Pure White Linen Robes (Bigdei Lavan · Lev 16:4)", "detail": "Talmud Rosh Hashanah 26a: To enter the Holy of Holies on Yom Kippur, the High Priest removed his gold vestments and wore humble white linen — teaching that before Heaven, sincerity and humility outweigh all outward splendor."},
            {"x": 42, "y": 58, "icon": "🌫️", "label": "Golden Firepan, Ladle & Fragrant Ketoret Cloud", "detail": "Leviticus 16:12–13: Carrying glowing embers and fine incense spices in hushed stillness, the Kohen Gadol prayed for peace, sustenance, and forgiveness for the entire House of Israel."},
            {"x": 79, "y": 48, "icon": "🏛️", "label": "Veil of the Holy of Holies (Parochet)", "detail": "Leviticus 16:30: 'For on this day atonement shall be made for you, to purify you from all your errors; before the Lord you shall be pure!' — reminding every soul that a clean slate is always possible."},
        ],
        "visual_details": [
            "Aaron the High Priest walking barefoot across sanctuary stones in pure, unadorned white linen robes (Bigdei Lavan) and white linen turban.",
            "A hammered golden firepan of glowing embers and a delicate golden ladle lifting a ribbon of fragrant silver-white Ketoret incense into a diagonal sunbeam.",
            "The tall woven tekhelet, argaman, and crimson Parochet curtain framed by shadowed gilded acacia sanctuary columns.",
        ],
        "torah_meaning": "Achrei Mot also proclaims 'VeChai Bahem — You shall LIVE by the mitzvot' (Lev 18:5): saving a single human life overrides nearly every commandment, proving how infinitely precious every life is to Heaven.",
        "takeaway": "Leave vanity at the door: pure humility and heartfelt prayer open the innermost gates of renewal.",
    },
    "/art/kedoshim-peah-corner-harvest-chesed.jpg": {
        "title": "Kedoshim — Pe'ah & Leket: Leaving the Corner of the Field in Dignity",
        "verse_anchor": "Leviticus 19:9–10 · Mishnah Pe'ah 1:1 & Rambam",
        "hotspots": [
            {"x": 14, "y": 72, "icon": "🌾", "label": "Untouched Golden Corner of Wheat (Pe'ah · Lev 19:9)", "detail": "Leviticus 19:9 & Mishnah Pe'ah 1:1: Farmers left the corner of every field unharvested so those in need could gather with full independence — one of the mitzvot with 'no upper limit' whose reward endures forever."},
            {"x": 36, "y": 42, "icon": "🤝", "label": "Farmer Stepping Back With Lowered Sickle", "detail": "Rashi (Lev 19:10): 'You shall leave them for the poor and the stranger' — the farmer steps back quietly without demanding thanks or spotlight, remembering that all abundance is a gift from G-d."},
            {"x": 68, "y": 64, "icon": "🧺", "label": "Widow, Child & Stranger Gleaning in Dignity (Leket)", "detail": "Rambam (Hilchot Matnot Aniyim 10:7): The highest forms of Tzedakah preserve the recipient's dignity and self-reliance — letting every neighbor harvest with their head held high."},
        ],
        "visual_details": [
            "A lush untouched golden corner of ripe standing wheat and fallen sheaves glowing in warm Judean sunset light.",
            "A kind bearded Israelite farmer lowering his sickle and gesturing welcomingly from beside ancient olive trees.",
            "A modest widow, her smiling young child, and an elderly traveler gathering golden stalks into woven harvest baskets.",
        ],
        "torah_meaning": "In Judaism, charity is called 'Tzedakah' (justice) — not mere pity. Leaving the corner of our harvest reminds us that sharing with the vulnerable is woven right into the fabric of a holy society.",
        "takeaway": "Real generosity protects dignity: share your abundance quietly so others can stand tall.",
    },
    "/art/kedoshim-veahavta-honor-elders-honest-scales.jpg": {
        "title": "Kedoshim — 'Love Your Neighbor as Yourself': Elders & Honest Scales",
        "verse_anchor": "Leviticus 19:18, 19:32 & 19:36 · Talmud Kiddushin 32b",
        "hotspots": [
            {"x": 33, "y": 50, "icon": "🙌", "label": "Rising Before the Elderly (Mipnei Seivah Takum)", "detail": "Leviticus 19:32 & Talmud Kiddushin 32b: 'You shall rise before the aged and honor the face of the elder' — honoring the wisdom, resilience, and dignity of every generation."},
            {"x": 75, "y": 49, "icon": "⚖️", "label": "Honest Scales & Stone Weights (Moznei Tzedek)", "detail": "Leviticus 19:35–36 & Talmud Shabbat 31a: The very first question asked of a soul in Heaven is 'Did you conduct your business with complete honesty?' Holiness begins at the marketplace counter!"},
            {"x": 63, "y": 56, "icon": "💛", "label": "'Love Your Neighbor as Yourself' (VeAhavta · Lev 19:18)", "detail": "Rabbi Akiva declared 'VeAhavta LeRe'acha Kamocha' the great overarching principle of the entire Torah — and Hillel taught: 'What is hateful to you, do not do to your fellow; the rest is commentary — now go and learn!'"},
        ],
        "visual_details": [
            "A respectful young Jewish man rising from a carved stone bench to offer his seat and steadying arm to a silver-haired elderly sage with a wooden staff.",
            "An honest marketplace merchant beneath a striped linen awning holding level gleaming brass hanging scales weighted with smooth stones.",
            "Warm smiling neighbors exchanging grain, figs, and goodwill across a sunlit ancient Jerusalem limestone courtyard.",
        ],
        "torah_meaning": "Parashat Kedoshim ('Be Holy!') teaches a revolutionary truth: holiness is not locked away on a mountaintop — it lives in honest weights, rising for elders, guarding speech, and loving your neighbor.",
        "takeaway": "Holiness happens in ordinary moments: honest business, rising for an elder, and treating every neighbor with love.",
    },
    "/art/emor-sacred-festivals-omer-counting.jpg": {
        "title": "Emor — Mo'adei Hashem: Sacred Festivals, Omer & Four Species",
        "verse_anchor": "Leviticus 23:1–44 · Sefer HaChinuch & Chassidus",
        "hotspots": [
            {"x": 22, "y": 76, "icon": "🌾", "label": "Tied Barley Sheaf (Sefirat HaOmer · Lev 23:15)", "detail": "Leviticus 23:15: Counting forty-nine days from Pesach's freedom to Shavuot's Torah — teaching that spiritual growth happens step by step when we make every single day count."},
            {"x": 53, "y": 73, "icon": "🎺", "label": "Shmurah Matzah, Kiddush Cup & Curved Shofar", "detail": "Leviticus 23:5–32: From the unleavened bread of Exodus freedom to the awakening call of the Rosh Hashanah Shofar and Yom Kippur renewal — the Jewish calendar weaves eternal meaning into every season."},
            {"x": 84, "y": 68, "icon": "🍋", "label": "Golden Etrog & Bound Lulav (Arba Minim · Lev 23:40)", "detail": "Midrash Vayikra Rabbah 30:12: Etrog (taste & fragrance), Lulav (taste), Myrtle (fragrance), and Willow (neither) represent four kinds of Jews — held tightly together as one bundle, because every single Jew is indispensable."},
        ],
        "visual_details": [
            "A freshly cut golden-green sheaf of barley tied with twine beside a softly burning antique brass oil lamp.",
            "Handmade round speckled Shmurah Matzah stacked on embroidered linen beside a silver Kiddush goblet and curved ram's horn Shofar.",
            "A bright golden Etrog on a silver dish next to an upright braided Lulav bound with myrtle and willow beneath leafy Sukkah boughs before twilight Judean hills.",
        ],
        "torah_meaning": "Leviticus 23 calls the festivals 'Mikra'ei Kodesh' — sacred convocations that Israel sanctifies through its calendar, proving that human communities partner with Heaven to make time holy.",
        "takeaway": "Don't just count the days — make each day count toward growth, joy, and unity.",
    },
    "/art/behar-shemittah-yovel-shofar-liberty.jpg": {
        "title": "Behar — Shemittah & Yovel: Sabbath of the Land & Proclaiming Liberty",
        "verse_anchor": "Leviticus 25:1–10 · Rashi & Liberty Bell Inscription",
        "hotspots": [
            {"x": 36, "y": 23, "icon": "📯", "label": "Jubilee Shofar Proclaiming Liberty (Yovel · Lev 25:10)", "detail": "Leviticus 25:10: 'Proclaim liberty throughout the land unto all its inhabitants!' — sounded on Yom Kippur of the 50th year, restoring ancestral homes and freeing every servant, and later cast onto America's Liberty Bell."},
            {"x": 19, "y": 56, "icon": "🌿", "label": "Resting Olive Terraces & Vineyards (Shemittah)", "detail": "Leviticus 25:4–6: Just as people rest every seventh day on Shabbat, the Land of Israel rests every seventh year — teaching humility, ecology, and deep trust in Divine providence."},
            {"x": 77, "y": 54, "icon": "🍇", "label": "Wide-Open Gate & Shared Harvest (Chesed & Gemach)", "detail": "Leviticus 25:6 & 35: During Shemittah, fences came down so neighbors and travelers shared freely — paired with Behar's command to lift up a struggling neighbor with an interest-free loan before they fall!"},
        ],
        "visual_details": [
            "An elderly bearded Israelite elder standing atop a sunlit limestone wall sounding the curved Jubilee ram's horn Shofar across the dawn hills of Judea.",
            "Lush resting olive groves and terraced vineyards bathed in peaceful morning sunlight with zero plows or labor.",
            "A wooden vineyard gate swung wide open beneath hanging purple grapes as a smiling family shares baskets of grapes and figs with a traveler.",
        ],
        "torah_meaning": "Rashi asks why Shemittah was explicitly revealed at Mount Sinai ('Behar Sinai'): to teach that even our land, finances, and economics belong to G-d and exist to foster freedom and compassion.",
        "takeaway": "Open your gates generously and help a neighbor stand tall before they fall — true wealth is measured in kindness.",
    },
    "/art/bechukotai-im-bechukotai-peace-rain-blessing.jpg": {
        "title": "Bechukotai — Gentle Rain & Peace in the Land (Chazak Sefer Vayikra!)",
        "verse_anchor": "Leviticus 26:3–13 & 26:44 · Rashi & Completing Leviticus",
        "hotspots": [
            {"x": 18, "y": 22, "icon": "🌧️", "label": "Gentle Seasonal Rain & Sun (Gishmei Brachah · Lev 26:4)", "detail": "Leviticus 26:4 & Rashi: 'I will give your rains in their due season' — blessing arrives gently, on Shabbat nights when people rest indoors, so fields flourish without disrupting daily life."},
            {"x": 29, "y": 58, "icon": "🌾", "label": "Abundant Vineyards, Olives & Wheat Terraces (Lev 26:5)", "detail": "Leviticus 26:5: 'Your threshing shall reach the grape harvest' — symbolizing overflowing abundance born when a community walks steadily forward ('Im Bechukotai Telechu') in Torah learning and kindness."},
            {"x": 71, "y": 64, "icon": "🕊️", "label": "Three Generations in Peace (Shalom Ba'Aretz · Chazak!)", "detail": "Leviticus 26:6 & Rashi: 'I will grant PEACE in the land' — Rashi notes that without peace, all wealth and harvest mean nothing; peace is the vessel that holds every blessing. Chazak, Chazak, VeNitchazek!"},
        ],
        "visual_details": [
            "Parting golden-amber sunset clouds pouring a gentle shimmering veil of seasonal blessing rain onto sunlit Judean hills.",
            "Flourishing hillside vineyards, olive groves, and golden wheat terraces glowing peacefully across the valley.",
            "Three joyful generations of a Jewish family gathered serenely beneath an ancient fruiting fig tree and grapevine trellis sharing figs, grapes, pomegranates, and bread.",
        ],
        "torah_meaning": "Even after warning of hard trials, Sefer Vayikra closes with an unbreakable promise of eternal love: 'Yet for all that, I will not reject them nor break My covenant with them' (Lev 26:44). Chazak, Chazak, VeNitchazek!",
        "takeaway": "Peace is the vessel that holds every other blessing — keep walking forward in Torah, and blessing meets every step.",
    },
    "/art/bamidbar-twelve-tribal-banners-encampment.jpg": {
        "title": "Bamidbar — Ish Al Diglo: Twelve Tribal Banners Around the Mishkan",
        "verse_anchor": "Numbers 1:2 & 2:1–34 · Midrash Bamidbar Rabbah 2:7",
        "hotspots": [
            {"x": 14, "y": 42, "icon": "🚩", "label": "Jewel-Toned Tribal Banners (Ish Al Diglo · Num 2:2)", "detail": "Midrash Bamidbar Rabbah 2:7: Each tribe flew a banner matching the exact gemstone color on the High Priest's Choshen — honoring unique family identity while marching together in unity."},
            {"x": 53, "y": 54, "icon": "🏛️", "label": "The Mishkan at the Exact Center of the Camp", "detail": "Numbers 2:2: Every tribe's tent faced inward toward the Sanctuary — teaching that holiness, Torah, and community sit at the heart of every Jewish home."},
            {"x": 73, "y": 82, "icon": "💎", "label": "Every Soul Counted With Love (Se'u Et Rosh · Num 1:2)", "detail": "Rashi (Num 1:1): Because Israel is so precious to G-d, He counts them again and again — just as someone lovingly counts their most treasured jewels one by one, leaving nobody overlooked."},
        ],
        "visual_details": [
            "Rippling woven linen tribal banners in sapphire blue, crimson, emerald, amethyst, and gold embroidered with subtle geometric borders along carved acacia poles.",
            "The complete four-quadrant Israelite encampment arranged in tranquil symmetry around the white-linen Mishkan courtyard and rising morning incense.",
            "Modest biblical families gathered calmly outside their desert tents beneath sunlit rose-ochre Sinai mountain cliffs.",
        ],
        "torah_meaning": "Parashat Bamidbar is always read just before Shavuot: Torah was given in an open wilderness (Bamidbar) so anyone who makes themselves humble and open like a desert can receive its wisdom freely.",
        "takeaway": "Celebrate your unique banner while keeping Torah and community at the center — every single person counts.",
    },
    "/art/naso-birkat-kohanim-priestly-blessing.jpg": {
        "title": "Nasso — Birkat Kohanim: The Threefold Priestly Blessing of Peace",
        "verse_anchor": "Numbers 6:22–27 · Talmud Sotah 38b & Rashi",
        "hotspots": [
            {"x": 36, "y": 46, "icon": "🙏", "label": "Kohanim Veiled in Tallitot on the Duchan (Num 6:23)", "detail": "Numbers 6:23 & Blessing Before Duchaning: Standing barefoot/in socks with faces and raised hands veiled beneath ivory Tallitot, the Kohanim bless 'with love' (B'Ahavah) as humble channels of Heaven's blessing."},
            {"x": 71, "y": 73, "icon": "👨‍👧‍👦", "label": "Father Sheltering Children Under His Tallit", "detail": "One of Judaism's most tender traditions: parents draw their children beneath their Tallit during Birkat Kohanim, whispering the timeless Friday-night blessing that shelters every generation."},
            {"x": 24, "y": 28, "icon": "🕊️", "label": "Threefold Blessing Culminating in Shalom (Num 6:24–26)", "detail": "Three verses of 3, 5, and 7 words rise toward their final crown — SHALOM (Peace). The Mishnah (Uktzin 3:12) declares: 'G-d found no vessel capable of holding blessing for Israel except Peace!'"},
        ],
        "visual_details": [
            "Three Orthodox Kohanim on the raised Duchan before a burgundy velvet Ark curtain, completely draped beneath flowing ivory-and-blue-striped wool Tallitot.",
            "A loving father wrapping his Tallit gently around his two peaceful, eyes-closed young children amidst a bowed multigenerational congregation.",
            "Warm diagonal golden afternoon sunlight streaming through arched Jerusalem limestone windows across the hushed sanctuary.",
        ],
        "torah_meaning": "The Torah concludes Birkat Kohanim with 'And I [G-d] will bless them' (Num 6:27) — reminding both Kohen and congregation that human kindness opens the channel, and Heaven fills it with peace.",
        "takeaway": "Speak words of blessing with love and humility — peace (Shalom) is the vessel that holds every gift.",
    },
    "/art/behaalotecha-silver-trumpets-aaron-kindling.jpg": {
        "title": "Beha'alotcha — Kindling the 7-Branch Menorah & Two Silver Trumpets",
        "verse_anchor": "Numbers 8:1–4 & 10:1–10 · Rashi & Ramban",
        "hotspots": [
            {"x": 36, "y": 45, "icon": "🕯️", "label": "Aaron Kindling the 7-Branch Menorah (Beha'alotcha)", "detail": "Rashi (Num 8:2): Why does the Torah say 'When you cause the lamps to RISE (Beha'alotcha)' rather than 'light'? Because a true teacher holds the flame until the other person's light rises independently on its own!"},
            {"x": 67, "y": 31, "icon": "🎺", "label": "Two Pure-Silver Trumpets (Chatzotzrot · Num 10:2)", "detail": "Numbers 10:2–10: Hammered from pure silver to summon the entire community in harmony, signal every journey forward, and rejoice on Rosh Chodesh and the Festivals."},
            {"x": 19, "y": 54, "icon": "📜", "label": "'Vayehi Binsoa Ha'Aron' — Opening the Torah Ark (Num 10:35)", "detail": "Beha'alotcha gives us the two verses framed by inverted Hebrew Nuns that we sing every Shabbat and Monday/Thursday whenever the Torah Ark opens in synagogues worldwide."},
        ],
        "visual_details": [
            "Aaron on the three-stepped stone pedestal inside the parted tekhelet and argaman sanctuary doorway gently kindling the exact seven-branched pure-gold Menorah.",
            "Two white-linen Kohanim in the sunlit Mishkan courtyard sounding two long straight hammered silver ceremonial trumpets (Chatzotzrot).",
            "White woven courtyard hangings glowing against sunlit Sinai sandstone cliffs under warm dawn clouds.",
        ],
        "torah_meaning": "Rashi notes that Aaron never grew tired or bored of lighting the exact same Menorah every single day for decades ('And Aaron did so' — Num 8:3): daily consistency performed with fresh love never fades.",
        "takeaway": "True leadership empowers others until their own flame rises independently — and stays faithful in daily light.",
    },
    "/art/shelach-grapes-eshkol-caleb-joshua-tzitzit.jpg": {
        "title": "Sh'lach — Caleb & Joshua Carrying the Grapes of Eshkol & Sky-Blue Tzitzit",
        "verse_anchor": "Numbers 13:23, 14:7 & 15:38–39 · Rashi & Talmud Sotah 34a",
        "hotspots": [
            {"x": 51, "y": 48, "icon": "🍇", "label": "Giant Cluster of Eshkol (Nachal Eshkol · Num 13:23)", "detail": "Numbers 13:23: A single enormous grape cluster borne on a pole between two carriers — proving that the exact same reality can spark either paralyzed fear or joyful faith, depending on how we choose to see."},
            {"x": 31, "y": 76, "icon": "🧵", "label": "White & Sky-Blue Tekhelet Tzitzit (Num 15:38–39)", "detail": "Numbers 15:38–39 closes Parashat Sh'lach right after the spies' failure of vision: 'Do not stray after your heart and your eyes' — the sky-blue thread echoes sea, sky, and Heaven, anchoring our sight in Torah truth."},
            {"x": 81, "y": 44, "icon": "🌿", "label": "'The Land Is Exceedingly Good!' (Tovah Ha'Aretz Me'od Me'od)", "detail": "Numbers 14:7–9: Amid ten fearful voices, Caleb and Joshua stood firm with pomegranates and figs in hand, declaring 'Aloh Na'aleh — We can surely go up and prevail!'"},
        ],
        "visual_details": [
            "Caleb and Joshua striding calmly down a sunlit terraced Judean vineyard trail bearing a massive purple grape cluster suspended from a wooden pole.",
            "Visible knotted white and sky-blue Tekhelet Tzitzit fringes hanging from the corners of Caleb's cream-linen four-cornered cloak.",
            "A companion carrying a woven wicker basket brimming with crimson pomegranates and ripe figs amidst olive groves.",
        ],
        "torah_meaning": "Parashat Sh'lach pairs the story of the Twelve Spies with the mitzvah of Tzitzit ('You shall SEE it and remember'): courage begins with training our eyes to notice G-d's promise rather than shrinking into a 'grasshopper mindset.'",
        "takeaway": "Don't shrink into fear of giants — train your eyes on possibility and speak with the courage of Caleb and Joshua.",
    },
    "/art/korach-aarons-blossoming-almond-staff.jpg": {
        "title": "Korach — Aaron's Blossoming Almond Staff in the Tent of Meeting",
        "verse_anchor": "Numbers 17:16–25 · Rashi & Pirkei Avot 1:12, 5:17",
        "hotspots": [
            {"x": 61, "y": 61, "icon": "🌸", "label": "Buds, White Blossoms & Ripe Almonds Overnight (Num 17:23)", "detail": "Numbers 17:23: Overnight, Aaron's dry wooden staff simultaneously sprouted buds, white five-petaled almond blossoms, and ripe almonds — showing that authentic spiritual leadership blossoms peacefully from humble service."},
            {"x": 22, "y": 40, "icon": "🕊️", "label": "Aaron's Quiet Humility (Ohev Shalom VeRodef Shalom)", "detail": "Pirkei Avot 1:12 praises Aaron as 'loving peace and pursuing peace, loving people and drawing them close to Torah' — he never fought for office, yet Heaven quietly confirmed his calling."},
            {"x": 64, "y": 74, "icon": "🪵", "label": "Tribal Staffs Before the Parochet (Machloket LeShem Shamayim)", "detail": "Pirkei Avot 5:17 contrasts Korach's divisive strife with Hillel and Shammai's respectful debate 'for the sake of Heaven': healthy disagreement listens and builds unity instead of tearing communities apart."},
        ],
        "visual_details": [
            "Plain seasoned wooden tribal staffs resting peacefully on a sky-blue and cream linen-draped cedar bench inside the Tent of Meeting before a geometric woven Parochet.",
            "Aaron's central staff miraculously bursting with fresh green buds, white almond flowers, and ripe almonds bathed in a warm golden morning sunbeam.",
            "Humble bearded elder Aaron in cream linen tunic and white turban standing quietly in reverent awe.",
        ],
        "torah_meaning": "The almond tree (Shaked) is the first tree in Israel to bloom each spring — symbolizing swift, gentle devotion. True leadership never grabs power through division; it serves humbly and bears lasting fruit.",
        "takeaway": "Choose respectful dialogue that builds peace over ego-driven strife — real leadership proves itself through quiet fruitfulness.",
    },
    "/art/chukat-song-of-the-well-miriam-spring.jpg": {
        "title": "Chukat — 'Ali Be'er!' The Song of the Well & Miriam's Desert Spring",
        "verse_anchor": "Numbers 21:16–18 · Rashi & Talmud Taanit 9a",
        "hotspots": [
            {"x": 42, "y": 68, "icon": "💧", "label": "Miriam's Traveling Well-Spring (Be'er Miriam · Num 21:17)", "detail": "Talmud Taanit 9a: For forty years in the arid wilderness, crystal-clear living water bubbled from this traveling rock in the merit of Miriam — teaching us never to overlook the quiet miracles sustaining us daily."},
            {"x": 17, "y": 42, "icon": "🪵", "label": "Princes & Elders Channeling Blessing With Staffs (Num 21:18)", "detail": "Numbers 21:18 & Rashi: 'The well that the princes dug with their staffs' — true leaders trace channels of Torah and kindness directly into every family's home."},
            {"x": 72, "y": 69, "icon": "🎶", "label": "Singing 'Ali Be'er!' — Gratitude in Every Generation", "detail": "Numbers 21:17: 'Spring up, O Well! Sing unto it!' — Israel sang not only for splitting seas, but for simple cool drinking water, proving that gratitude (Hakarat HaTov) turns ordinary moments into song."},
        ],
        "visual_details": [
            "A rounded Sinai limestone boulder overflowing with sparkling turquoise-and-silver spring water cascading into a lush reed-fringed desert pool.",
            "Dignified bearded Israelite elders holding wooden staffs beside modest women lifting frame-drums in joyful song beneath rose-ochre canyon cliffs.",
            "Smiling mothers and children dipping terracotta pitchers and clay cups into the clear rippling waters.",
        ],
        "torah_meaning": "Parashat Chukat teaches two twin lessons: humble wonder before Divine wisdom beyond full human logic (Chok), and overflowing gratitude ('Ali Be'er!') for the living waters of Torah and Miriam's enduring merit.",
        "takeaway": "Sing for the everyday water as joyfully as for grand miracles — gratitude unlocks hidden springs everywhere.",
    },
    "/art/balak-mah-tovu-tents-of-jacob.jpg": {
        "title": "Balak — 'Mah Tovu Ohalecha Yaakov': The Goodly Tents of Israel",
        "verse_anchor": "Numbers 24:5–6 · Rashi & Talmud Bava Batra 60a",
        "hotspots": [
            {"x": 80, "y": 74, "icon": "⛺", "label": "Tents Angled for Privacy (Mah Tovu · Num 24:5)", "detail": "Rashi & Talmud Bava Batra 60a: Why did Israel's camp turn curses into blessing? Because no tent's doorway faced directly into a neighbor's — honoring privacy, modesty, and Shalom Bayit in every home!"},
            {"x": 61, "y": 45, "icon": "🏛️", "label": "Mishkan & Synagogues (Mishkenotecha Yisrael)", "detail": "Talmud Sanhedrin 105b explains 'Your tents and dwellings' as Israel's synagogues and houses of Torah study — the exact verse Jews recite every morning upon entering Shul!"},
            {"x": 53, "y": 65, "icon": "🌿", "label": "Brooks, Gardens & Cedars Beside Water (Num 24:6)", "detail": "Numbers 24:6: 'Like winding brooks, like gardens beside a river, like cedar trees beside water' — a community rooted in privacy, respect, and Torah flourishes across every generation."},
        ],
        "visual_details": [
            "Sweeping golden-hour view from a sunlit Moabite limestone ridge looking down across the orderly Israelite encampment in the Jordan Valley.",
            "Rows of modest cream-and-sand linen tents carefully angled away from neighbors' doorways beside winding silver-blue streams, date palms, and cedar groves.",
            "The white-linen Mishkan courtyard glowing at the center of the valley with calm golden incense ascending beneath sunbeams.",
        ],
        "torah_meaning": "The very first words we pray upon entering any synagogue worldwide — 'Mah Tovu Ohalecha Yaakov' — come from Parashat Balak, proving that Heaven transforms opposition into eternal blessing when Jewish homes radiate dignity and mutual respect.",
        "takeaway": "Respect for a neighbor's privacy and warmth inside the home turn ordinary tents into sanctuaries worthy of blessing.",
    },
    "/art/pinchas-daughters-zelophehad-justice.jpg": {
        "title": "Pinchas — The Five Wise Daughters of Zelophehad Advocating for Justice",
        "verse_anchor": "Numbers 27:1–11 · Rashi & Talmud Bava Batra 119b",
        "hotspots": [
            {"x": 76, "y": 45, "icon": "🌟", "label": "Five Wise Sisters (Benot Tzelofchad · Num 27:1)", "detail": "Mahlah, Noah, Hoglah, Milcah, and Tirzah! Talmud Bava Batra 119b praises them as wise Torah scholars and righteous women whose deep love for the Land of Israel inspired a permanent Torah law."},
            {"x": 24, "y": 46, "icon": "📜", "label": "Moses's Humility: Bringing Their Case to G-d (Num 27:5)", "detail": "Rather than pretending to know every answer, Moses listened with deep respect and brought their case directly to Heaven — receiving G-d's affirmation: 'Ken Benot Tzelofchad Dovrot — They speak rightly!'"},
            {"x": 42, "y": 73, "icon": "🫒", "label": "Eternal Inheritance & Justice in Eretz Yisrael (Num 27:8)", "detail": "Numbers 27:7–8: Their courageous, respectful advocacy established equal dignity and inheritance rights in the Torah for all future generations."},
        ],
        "visual_details": [
            "Five modest, dignified Israelite sisters standing in calm unity on the right before the sunlit Tent of Meeting courtyard.",
            "Humble bearded Moses with wooden staff, High Priest Elazar in ivory-and-blue robe, and attentive elders listening respectfully beneath a woven awning.",
            "An unrolled blank cream parchment scroll beside an olive branch and earthenware vessel on a low cedar table.",
        ],
        "torah_meaning": "In Parashat Pinchas, G-d Himself affirms five courageous sisters' love for the Land of Israel — showing that sincere, respectful questions rooted in love of Torah and community expand justice for everyone.",
        "takeaway": "Speak up with wisdom and respect for what is right — and lead with Moses's humility to listen and learn.",
    },
    "/art/matot-sacred-word-keeping-promises.jpg": {
        "title": "Matot — 'Lo Yachel Devaro': Keeping One's Sacred Word & Brotherhood",
        "verse_anchor": "Numbers 30:3 & 32:16–24 · Rashi on Children Before Possessions",
        "hotspots": [
            {"x": 49, "y": 66, "icon": "🤝", "label": "Clasped Hands: Honoring Every Promise (Lo Yachel Devaro)", "detail": "Numbers 30:3 opens Parashat Matot with the sanctity of speech: 'He shall not break his word; according to all that proceeds from his mouth he shall do' — human words create sacred trust."},
            {"x": 61, "y": 40, "icon": "👨‍👧‍👦", "label": "Moses's Priority Rule: Children Before Flocks (Num 32:24)", "detail": "Rashi (Num 32:16 & 24): Reuben and Gad mentioned building sheepfolds BEFORE cities for their children — Moses gently reversed the order: 'Build cities for your little ones FIRST!' Family always outranks possessions."},
            {"x": 24, "y": 26, "icon": "🐑", "label": "Pastures of Gilead & Mutual Responsibility (Arvut · Num 32:6)", "detail": "Numbers 32:6 & 17: 'Shall your brothers go forward while you sit here?' Reuben and Gad pledged to cross ahead to help every fellow tribe settle safely before enjoying their own pastures."},
        ],
        "visual_details": [
            "Dignified bearded elders of Reuben, Gad, and Israel clasping hands in honorable covenant along the sunlit eastern bank of the Jordan River.",
            "Humble bearded Moses raising his hand in wise, gentle guidance reminding the tribes to place children and families first.",
            "Green rolling pastures of Gilead dotted with peaceful flocks of sheep and stone sheepfolds glowing at golden sunset.",
        ],
        "torah_meaning": "Parashat Matot binds two pillars of Jewish character: keeping our word as sacred (Lo Yachel Devaro) and never settling comfortably on the sidelines while our brothers and sisters still need our help (Arvut).",
        "takeaway": "Keep your promises faithfully, put family and children before possessions, and always show up for your community.",
    },
    "/art/masei-forty-two-journeys-cities-of-refuge.jpg": {
        "title": "Masei — Forty-Two Journeys & the City of Refuge (Chazak Sefer Bamidbar!)",
        "verse_anchor": "Numbers 33:1–2 & 35:11–14 · Baal Shem Tov & Talmud Makkot 10b",
        "hotspots": [
            {"x": 27, "y": 58, "icon": "🏛️", "label": "Levite Hosts at the Open City of Refuge (Ir Miklat)", "detail": "Numbers 35:11–14: Six Levite Cities of Refuge welcomed accidental offenders with safety, Torah teachers, and dignity — proving Jewish law unites accountability with deep compassion and second chances."},
            {"x": 61, "y": 55, "icon": "🛤️", "label": "Forty-Two Wilderness Journeys (Eleh Masei · Num 33:1)", "detail": "The Baal Shem Tov teaches that every soul travels through 42 life stages — even difficult wilderness detours become sacred stepping-stones forward when remembered with faith and gratitude."},
            {"x": 76, "y": 71, "icon": "🪨", "label": "Smooth Roads & Clear Waymarkers (Chazak Sefer Bamidbar!)", "detail": "Talmud Makkot 10b required roads to every City of Refuge to be doubly wide, smooth, and clearly marked — and as we complete the Book of Numbers we rise together and proclaim: Chazak, Chazak, VeNitchazek!"},
        ],
        "visual_details": [
            "A broad, smooth stone-edged road winding from sunlit desert canyons beside the calm Jordan Valley up to an open limestone hilltop gate.",
            "Two gentle bearded Levite hosts holding terracotta water pitchers welcoming a humble traveler at the City of Refuge gate amid olive groves.",
            "A plain natural stacked-stone wayside cairn marking the welcoming fork bathed in golden morning light.",
        ],
        "torah_meaning": "Sefer Bamidbar closes by retracing all forty-two journeys right at the threshold of the Promised Land — teaching that no honest step of our journey is ever wasted. Chazak, Chazak, VeNitchazek!",
        "takeaway": "Every stage of your journey builds strength — keep the roads of compassion wide open, and go from strength to strength!",
    },
    "/art/devarim-moses-farewell-teaching-jordan.jpg": {
        "title": "Devarim — Moses's Loving Farewell Discourse Overlooking the Jordan",
        "verse_anchor": "Deuteronomy 1:1–5, 1:17 & 1:31 · Rashi on Gentle Guidance",
        "hotspots": [
            {"x": 34, "y": 40, "icon": "🗣️", "label": "Moses's Gentle Farewell Words (Eleh HaDevarim · Deut 1:1)", "detail": "Rashi (Deut 1:1): Moses hinted gently at past mistakes using quiet place names rather than embarrassing anyone — proving real leadership corrects with dignity, privacy, and deep love."},
            {"x": 72, "y": 66, "icon": "👨‍👧", "label": "'As a Father Carries His Child' & Equal Justice (Deut 1:17, 31)", "detail": "Deuteronomy 1:31 recalls G-d carrying Israel gently like a parent cradling a child, paired with 1:17's timeless courtroom ethic: 'Listen equally to small and great alike; fear no human face!'"},
            {"x": 61, "y": 44, "icon": "🏞️", "label": "Threshold of the Jordan & Promised Land (Deut 1:8)", "detail": "Standing on the sunlit plains of Moab right across the Jordan River, Moses turns forty years of memory into clarity and courage for a new generation entering Eretz Yisrael."},
        ],
        "visual_details": [
            "Humble silver-bearded Moses beneath a gnarled ancient acacia tree gesturing warmly with open welcoming palms.",
            "A rapt multigenerational Israelite assembly — elders, mothers in sapphire headscarves, and fathers holding young children tenderly on their knees.",
            "The winding blue-silver Jordan River curving across golden sunlit hills toward the Promised Land.",
        ],
        "torah_meaning": "Sefer Devarim ('Words') opens the final five weeks of Moses's life: his parting gift is not commands shouted from afar, but heartfelt storytelling, memory, and love spoken eye-to-eye.",
        "takeaway": "Offer guidance with dignity and love — and remember how far you have already been carried.",
    },
    "/art/vaetchanan-shema-mezuzah-tefillin-teaching.jpg": {
        "title": "Vaetchanan — Shema Yisrael: Tefillin, Slanted Mezuzah & Teaching Children",
        "verse_anchor": "Deuteronomy 6:4–9 · Talmud Menachot 33a & Rashi",
        "hotspots": [
            {"x": 41, "y": 58, "icon": "🖤", "label": "Tefillin of Arm & Mind (Shel Yad & Shel Rosh · Deut 6:8)", "detail": "Deuteronomy 6:8: 'Bind them as a sign upon your hand and between your eyes' — aligning heart (left arm), mind (head), and daily actions in wholehearted love of G-d."},
            {"x": 87, "y": 31, "icon": "🚪", "label": "Slanted Silver Mezuzah on the Doorpost (Deut 6:9)", "detail": "Mounted diagonally on the right-hand doorpost — a loving Halachic compromise between Rashi (vertical) and Rabbeinu Tam (horizontal) teaching that Shalom Bayit (home harmony) outweighs winning arguments!"},
            {"x": 50, "y": 82, "icon": "📜", "label": "'VeShinantam LeVanecha' — Teaching Our Children (Deut 6:7)", "detail": "Immediately after proclaiming 'Shema Yisrael', the Torah commands teaching Torah warmly across generations — turning ordinary afternoons into living Jewish continuity."},
        ],
        "visual_details": [
            "A loving bearded father in dark kippah and striped Tallit tenderly helping his smiling Bar-Mitzvah-age son wrap black leather Tefillin on his left arm and forehead.",
            "A smiling modest mother in earthen-rose linen lifting her joyful young daughter to touch a gleaming slanted silver Mezuzah on the right stone doorpost.",
            "A completely unrolled blank cream parchment scroll beside a carved wooden pointer on a cedar courtyard bench bathed in golden Jerusalem sunlight.",
        ],
        "torah_meaning": "Parashat Vaetchanan (read every year on Shabbat Nachamu, the Shabbat of Comfort) gives Judaism its eternal heartbeat: Shema Yisrael — Listen deeply, love wholeheartedly, and pass the warmth to your children.",
        "takeaway": "Love, harmony, and daily presence turn a doorway into a sanctuary and a home into an eternal classroom.",
    },
    "/art/eikev-seven-species-birkat-hamazon-gratitude.jpg": {
        "title": "Eikev — The Seven Species of Israel & Birkat HaMazon (Grace After Meals)",
        "verse_anchor": "Deuteronomy 8:7–10 & 8:3 · Talmud Berakhot 48b",
        "hotspots": [
            {"x": 53, "y": 67, "icon": "🍞", "label": "Birkat HaMazon — Grace After Meals (Deut 8:10)", "detail": "Deuteronomy 8:10: 'And you shall eat, be satisfied, and bless the Lord your G-d for the good land He has given you' — Judaism's unique Torah command to thank G-d AFTER we are already full, when gratitude is hardest to remember!"},
            {"x": 64, "y": 77, "icon": "🍇", "label": "All Seven Species of Eretz Yisrael (Shivat HaMinim · Deut 8:8)", "detail": "Wheat, barley, grapes, figs, pomegranates, olive oil, and date honey — all seven classic blessings of the Land of Israel, celebrating nourishment, joy, wisdom, and sweetness."},
            {"x": 34, "y": 46, "icon": "🙏", "label": "Three Generations of Humility & Gratitude (Deut 8:3, 17)", "detail": "Guarding against saying 'My own power and might earned me this wealth' — remembering around the family table that 'humanity does not live by bread alone' keeps every blessing sweet."},
        ],
        "visual_details": [
            "Three joyful generations (bearded grandfather, smiling parents, and two bright-eyed children) gathered in warm thanksgiving around a carved cedar table on a sunlit Judean limestone veranda.",
            "Two freshly baked braided bread loaves beside all Seven Species in crisp clarity: wheat, bearded barley, deep-purple grapes, halved figs, ruby pomegranates, a glass cruse of olive oil with olive branches, and amber date-honey with Medjool dates.",
            "Sunlit terraced olive hills and cypress trees stretching peacefully across Judea beyond the limestone arches.",
        ],
        "torah_meaning": "Anyone can pray when hungry; Parashat Eikev asks us to pause and bless when we are completely full — turning everyday meals into moments of awe, humility, and family joy.",
        "takeaway": "Pause to say thank you when life is abundant — gratitude turns every meal and every small blessing into joy.",
    },
    "/art/reeh-open-hand-tzedakah-festival-joy.jpg": {
        "title": "Re'eh — 'Surely Open Your Hand Wide': Dignified Tzedakah & Festival Joy",
        "verse_anchor": "Deuteronomy 11:26, 15:7–11 & 16:14 · Rambam Hilchot Matnot Aniyim 10:4",
        "hotspots": [
            {"x": 40, "y": 60, "icon": "🧺", "label": "'Surely Open Your Hand Wide' (Patoach Tiftach · Deut 15:8)", "detail": "Deuteronomy 15:8 repeats the verb twice ('open, surely open'): Talmud Bava Metzia 31b teaches us to give generously again and again, eye-to-eye, with a warm smile that preserves every neighbor's complete dignity."},
            {"x": 80, "y": 60, "icon": "🍷", "label": "Shared Festival Joy (VeSamachta BeChagecha · Deut 16:14)", "detail": "Rambam writes that feasting alone behind closed doors is not festival joy — true Jewish celebration welcomes the stranger, the elder, the widow, and every lonely neighbor around the table!"},
            {"x": 31, "y": 34, "icon": "✨", "label": "Choosing Blessing Today (Re'eh Anochi Noten · Deut 11:26)", "detail": "Parashat Re'eh opens with radical empowerment: 'See! I place before you today blessing' — every morning invites us to choose generosity, compassion, and light."},
        ],
        "visual_details": [
            "A humble bearded householder warmly offering a woven basket brimming with round loaves, crimson pomegranates, figs, and a tied linen pouch eye-to-eye to a dignified widow and her smiling young son.",
            "A joyful multigenerational festival table gathered beneath a shaded grapevine pergola in a sunlit Jerusalem limestone courtyard.",
            "Warm golden afternoon light uniting discreet giving and shared community celebration.",
        ],
        "torah_meaning": "Parashat Re'eh links free choice ('See, I set before you blessing') directly to open-handed Tzedakah and inclusive festival joy — because the truest measure of blessing is how widely we share it.",
        "takeaway": "Open your hand with a warm face and open your table to others — joy multiplies the moment it is shared.",
    },
    "/art/shoftim-tzedek-tzedek-tirdof-city-gates.jpg": {
        "title": "Shoftim — 'Tzedek, Tzedek Tirdof': Courts of Justice at Every City Gate",
        "verse_anchor": "Deuteronomy 16:18–20 · Mishnah Sanhedrin 1:1 & R. Bunim of Peshischa",
        "hotspots": [
            {"x": 40, "y": 71, "icon": "⚖️", "label": "'Justice, Justice Shall You Pursue!' (Tzedek Tzedek · Deut 16:20)", "detail": "Why say 'Justice' twice? Rabbi Bunim of Peshischa explains: pursue righteous goals ONLY through righteous means — even noble ends never justify dishonest shortcuts!"},
            {"x": 28, "y": 45, "icon": "🏛️", "label": "Three Judges at Every City Gate (Beit Din · Deut 16:18)", "detail": "Mishnah Sanhedrin 1:1 places impartial courts of three judges right at the public city gates — and Chassidus teaches that our eyes, ears, and lips are our personal 'gates' to guard with integrity."},
            {"x": 78, "y": 51, "icon": "🤝", "label": "Equal Standing for Rich & Poor (Lo Takir Panim · Deut 16:19)", "detail": "Talmud Shevuot 30a requires merchant and humble farmer to stand equally before the court — reminding every community that dignity and fairness belong equally to every human soul."},
        ],
        "visual_details": [
            "Three dignified silver-bearded Beit Din judges in ivory, earth, and indigo robes listening calmly beneath sunlit limestone city gate arches.",
            "A gleaming, perfectly level antique brass balance scale resting beside a blank cream parchment scroll on a carved cedar bench.",
            "A prosperous merchant in ochre cloak and a humble farmer in homespun tunic extending open hands in calm, equal resolution overlooking Judean olive hills.",
        ],
        "torah_meaning": "Parashat Shoftim sets the blueprint for an ethical society: independent courts, zero bribery, a humble king who carries his own Torah scroll, and even protecting fruit trees in hardship (Bal Tashchit).",
        "takeaway": "Pursue fairness through fair means, listen equally to every voice, and guard the gates of your own speech and choices.",
    },
    "/art/ki-teitzei-hashavat-aveidah-returning-lost-sheep.jpg": {
        "title": "Ki Teitzei — Returning a Lost Lamb (Hashavat Aveidah), Bird's Nest & Roof Parapet",
        "verse_anchor": "Deuteronomy 22:1–8 · Talmud Bava Metzia 30b & Sefer HaChinuch",
        "hotspots": [
            {"x": 36, "y": 78, "icon": "🐑", "label": "Returning a Neighbor's Lost Lamb (Hashavat Aveidah · Deut 22:1)", "detail": "Deuteronomy 22:1–3: 'Lo Tuchal LeHitalem — You may not look away!' Jewish ethics forbids walking past a neighbor's lost property or need; we actively care and restore what is missing."},
            {"x": 21, "y": 15, "icon": "🕊️", "label": "Mother Bird & Nest (Shiluach HaKen · Deut 22:6)", "detail": "Deuteronomy 22:6–7 commands sensitivity to a mother songbird over her nest — training our hearts in compassion toward every single creature G-d created."},
            {"x": 78, "y": 18, "icon": "🧱", "label": "Roof Safety Parapet (Ma'akeh · Deut 22:8)", "detail": "Deuteronomy 22:8: 'Make a guardrail for your roof' — Judaism treats proactive safety and removing hazards from our homes and communities as a full sacred mitzvah protecting life!"},
        ],
        "visual_details": [
            "A kind young Israelite shepherd gently leading a fluffy stray white lamb through an open wooden courtyard gate into the joyful arms of his relieved elderly neighbor.",
            "A tiny mother songbird perched peacefully beside her woven twig nest on an arching sunlit olive branch overhead.",
            "A sturdy waist-high carved limestone safety parapet wall crowning the neighbor's flat stone rooftop in golden Judean afternoon light.",
        ],
        "torah_meaning": "Parashat Ki Teitzei contains 74 mitzvot — more than any other portion — proving that holiness is woven into everyday care: returning lost items, preventing hazards, paying workers on time, and kindness to animals.",
        "takeaway": "Never look away when you can help — return what is lost, keep spaces safe, and show compassion to every living creature.",
    },
    "/art/ki-tavo-bikkurim-joyful-procession-jerusalem.jpg": {
        "title": "Ki Tavo — Mitzvat Bikkurim: The Joyful First-Fruits Procession to Jerusalem",
        "verse_anchor": "Deuteronomy 26:1–11 · Mishnah Bikkurim 3:2–4",
        "hotspots": [
            {"x": 41, "y": 61, "icon": "🧺", "label": "First-Fruits Baskets (Mitzvat Bikkurim · Deut 26:2–11)", "detail": "Deuteronomy 26:2–11: Farmers tied a ribbon around the very first ripe fruit and carried it in a woven basket to Jerusalem, declaring gratitude ('Hakarat HaTov') and rejoicing in all the good G-d has given!"},
            {"x": 50, "y": 50, "icon": "🎶", "label": "The Flute Leading the Pilgrims (Chalil · Mishnah Bikkurim 3:3)", "detail": "Mishnah Bikkurim 3:3: Whole villages walked together behind a wooden reed flute all the way up to Jerusalem — proving that gratitude becomes doubly joyful when celebrated as a community."},
            {"x": 82, "y": 57, "icon": "🙌", "label": "Jerusalem's Artisans Rising in Welcome (Mishnah Bikkurim 3:3)", "detail": "Even busy craftsmen stood up from their workbenches to greet every pilgrim: 'Our brothers, welcome in peace!' — honoring simple gratitude and hospitality above social rank."},
        ],
        "visual_details": [
            "Joyful Israelite farmers, smiling mothers, and delighted children ascending a sunlit stone highway carrying woven wicker baskets overflowing with grapes, pomegranates, figs, and wheat sheaves.",
            "A cheerful bearded musician playing a wooden reed flute (Chalil) at the head of the festive procession.",
            "Welcoming Jerusalem elders and artisans stepping out from sunlit stone workshops beneath the distant golden Temple walls.",
        ],
        "torah_meaning": "Parashat Ki Tavo teaches that gratitude is not passive — it is an active celebration! Naming our blessings out loud turns ordinary harvests into lasting joy ('VeSamachta BeChol HaTov').",
        "takeaway": "Celebrate your blessings out loud with joy, and always stand up to welcome others in peace.",
    },
    "/art/nitzavim-all-israel-standing-together-choose-life.jpg": {
        "title": "Nitzavim — 'Atem Nitzavim Hayom Kulchem': All Israel United & 'Choose Life!'",
        "verse_anchor": "Deuteronomy 29:9–14 & 30:11–19 · Rashi & Pre-Rosh Hashanah Unity",
        "hotspots": [
            {"x": 34, "y": 41, "icon": "📜", "label": "'It Is Not in Heaven' & 'Choose Life!' (Deut 30:12–19)", "detail": "Deuteronomy 30:12–19: Torah and Teshuvah (return) are never locked far away in heaven or across the sea — 'it is very near to you, in your mouth and in your heart, to do it — therefore CHOOSE LIFE!'"},
            {"x": 61, "y": 66, "icon": "👨‍👩‍👧‍👦", "label": "All Generations Standing Together (Atem Nitzavim · Deut 29:9–14)", "detail": "Always read right before Rosh Hashanah: elders, judges, parents, babies, and future souls yet unborn stand together as one indivisible family — unity (Achdut) is our greatest merit entering the New Year."},
            {"x": 84, "y": 74, "icon": "🪵", "label": "From Woodchopper to Water-Drawer (Deut 29:10)", "detail": "Deuteronomy 29:10 explicitly names humble wood-gatherers and water-carriers right beside tribal leaders — proving every single person in the community holds equal sacred dignity!"},
        ],
        "visual_details": [
            "Humble silver-bearded Moses standing on a sunlit limestone rock holding a completely blank cream parchment scroll close to his chest while gesturing warmly toward the people.",
            "All ten ranks of Israel standing shoulder-to-shoulder at golden sunrise — elders, mothers cradling infants and toddlers, craftsmen, wood-gatherer with tied twigs, and smiling water-carrier with clay jug.",
            "A radiant rose-gold dawn illuminating a lush green olive valley and winding river beyond.",
        ],
        "torah_meaning": "Parashat Nitzavim reminds us every year on the threshold of Rosh Hashanah that nobody is ever too far to return, every single person matters equally, and every morning we hold the power to choose life.",
        "takeaway": "Stand united with equal dignity for every neighbor — and remember that growth and choosing life are always within reach.",
    },
    "/art/vayeilech-hakhel-writing-torah-scroll-generation.jpg": {
        "title": "Vayeilech — Mitzvat Hakhel & the 613th Mitzvah: Writing a Sefer Torah",
        "verse_anchor": "Deuteronomy 31:10–13 & 31:19 · Mishnah Sotah 7:8 & Talmud Chagigah 3a",
        "hotspots": [
            {"x": 42, "y": 47, "icon": "📜", "label": "Mitzvat Hakhel: Public Torah Assembly (Deut 31:10–12)", "detail": "Once every seven years on Sukkot after Shemittah, all Israel gathered around a wooden Bimah in Jerusalem (Mishnah Sotah 7:8) to hear Torah read aloud together — renewing national unity and awe."},
            {"x": 68, "y": 55, "icon": "👨‍👩‍👧", "label": "Men, Women & Little Children Together (Chagigah 3a)", "detail": "Talmud Chagigah 3a asks: why bring tiny children who cannot yet understand every word? To reward those who bring them and plant the warmth, melody, and belonging of Torah in their souls from infancy!"},
            {"x": 73, "y": 78, "icon": "🪶", "label": "613th Mitzvah: Writing a Sefer Torah (Deut 31:19)", "detail": "The final mitzvah of all 613 commands every Jew to write (or own a share in) a Torah scroll — ensuring Torah is never a museum relic, but freshly handwritten by every living generation."},
        ],
        "visual_details": [
            "A humble silver-bearded elder standing on a sapphire-draped cedar Bimah beside a grand open blank Torah scroll bathed in golden courtyard sunbeams.",
            "Men, modest mothers holding babies, and bright-eyed children gathered closely in attentive joy around the sunlit Jerusalem stone arches.",
            "A kind bearded scribe (Sofer) in the right foreground gently guiding a smiling boy's hand holding a white goose-feather quill over a fresh blank parchment scroll.",
        ],
        "torah_meaning": "Parashat Vayeilech ('And Moses Went') teaches that true spiritual vitality never stops moving forward: assemble every generation in unity (Hakhel), and hand the quill directly to our children!",
        "takeaway": "Keep growing forward at every age, welcome every child into the warmth of community, and write your own chapter in Torah.",
    },
    "/art/haazinu-song-of-heaven-earth-rain-dew.jpg": {
        "title": "Ha'Azinu — Moses's Song of Heaven & Earth: Rain, Dew & the Watchful Eagle",
        "verse_anchor": "Deuteronomy 32:1–2, 32:11 & 32:44 · Rashi on Gentle Teaching",
        "hotspots": [
            {"x": 24, "y": 36, "icon": "🎶", "label": "Moses & Joshua Singing Ha'Azinu (Deut 32:1, 44)", "detail": "Moses calls heaven and earth as eternal witnesses and shares the podium humbly with Joshua — teaching that authentic leadership passes the song smoothly to the next generation."},
            {"x": 75, "y": 15, "icon": "🦅", "label": "Like an Eagle Carrying Its Young (KeNesher · Deut 32:11)", "detail": "Rashi (Deut 32:11): Unlike other birds, an eagle carries its chicks gently ON TOP of its own wings to shield them from every arrow below — Torah's tender portrait of G-d's protective love across history!"},
            {"x": 64, "y": 74, "icon": "🌧️", "label": "Torah Like Gentle Rain & Morning Dew (Deut 32:2)", "detail": "Deuteronomy 32:2: 'May my teaching drop like rain, my speech distill like dew' — true Torah wisdom never overwhelms or crushes; it refreshes every soul gently like morning dew on wildflowers."},
        ],
        "visual_details": [
            "Humble silver-bearded Moses lifting open palms in serene poetic praise beside faithful Joshua on a sunlit limestone ridge.",
            "A majestic eagle gliding gently above two eaglets in a high cliffside nest bathed in golden sunrise rays.",
            "Modest Israelite families and children seated peacefully amid blooming wildflower grass and olive groves in gentle morning mist.",
        ],
        "torah_meaning": "Parashat Ha'Azinu turns Israel's entire history into a timeless poem of faith and resilience — reminding us that even after storms, Heaven's love hovers over us like an eagle's wings.",
        "takeaway": "Speak truth gently like morning dew — and trust that you are carried on eagle's wings through every season.",
    },
    "/art/vezot-haberachah-simchat-torah-blessing-dance.jpg": {
        "title": "V'Zot HaBerachah & Simchat Torah — Dancing in Joy & Rolling Back to Genesis!",
        "verse_anchor": "Deuteronomy 33:4 & 34:12 · Chassidus on Hakafot & Kol HaNe'arim",
        "hotspots": [
            {"x": 50, "y": 50, "icon": "💃", "label": "Hakafot: Dancing With Closed Torah Scrolls (Deut 33:4)", "detail": "Why dance with the Torah closed in its velvet mantle? Chassidus explains: when open, scholars and beginners differ — when closed and hugged in joyous dance, EVERY Jew is an equal heir ('Morashah Kehilat Yaakov')!"},
            {"x": 73, "y": 63, "icon": "🍎", "label": "Children's Simchat Torah Flags & Red Apples (Kol HaNe'arim)", "detail": "On Simchat Torah every single child is called up together beneath a giant Tallit ('Kol HaNe'arim') — celebrating that the joy of Torah belongs right in our children's hands!"},
            {"x": 31, "y": 34, "icon": "♾️", "label": "Unbroken Circle: Finishing Deuteronomy & Starting Genesis!", "detail": "The very moment we read Deuteronomy's final words ('before the eyes of all Israel' — Deut 34:12), we immediately roll back to Genesis 1:1 ('Bereshit') — proving Jewish learning never ends!"},
        ],
        "visual_details": [
            "A joyful silver-bearded Rabbi and smiling father in festive Tallitot dancing arm-in-arm cradling royal sapphire and burgundy velvet Torah scrolls with gleaming silver crowns.",
            "Delighted Jewish boys and girls waving colorful uninscribed silk celebration flags topped with shiny red apples around the Hakafot circle.",
            "An open candlelit wooden Holy Ark glowing warmly inside an ancient Jerusalem limestone courtyard surrounded by clapping elders and smiling women.",
        ],
        "torah_meaning": "V'Zot HaBerachah crowns all Five Books of Moses with Moses's individual blessing for every single tribe — and Simchat Torah turns that completion into an eternal circle of joy!",
        "takeaway": "Celebrate Torah with pure joy and zero barriers — finishing one chapter always opens the door to begin again!",
    },
    "/art/chayei-sara-rebecca-kindness-well-camels.jpg": {
        "title": "Chayei Sara — Rebecca's Extraordinary Kindness (Chesed) at the Well",
        "verse_anchor": "Genesis 24:15–21 & 24:67 · Rashi on Sarah's Continuing Light",
        "hotspots": [
            {"x": 50, "y": 69, "icon": "💧", "label": "Rebecca's Unprompted Kindness (Chesed · Gen 24:18–20)", "detail": "Eliezer asked only for a sip for himself — Rebecca joyfully ran back and forth drawing hundreds of gallons for all ten thirsty camels, showing true greatness lives in unrequested generosity!"},
            {"x": 75, "y": 67, "icon": "🐪", "label": "Compassion for All Creatures (Tza'ar Ba'alei Chaim)", "detail": "The Sages marvel that Abraham's home tested its future Matriarch NOT by wealth or lineage, but by how tenderly she cared for a dusty stranger and silent thirsty animals!"},
            {"x": 16, "y": 42, "icon": "🕯️", "label": "Eliezer's Quiet Wonder & Sarah's Returning Miracles (Gen 24:67)", "detail": "When Isaac brought Rebecca into Sarah's tent, Sarah's three miracles immediately returned: her Shabbat candles burned week to week, blessing filled the bread, and the Cloud of Glory rested over the home!"},
        ],
        "visual_details": [
            "Modest sapphire-robed Rebecca tilting a heavy terracotta pitcher to pour sparkling water into a carved stone watering trough at golden sunset.",
            "Ten gentle desert camels resting and drinking eagerly beside the ancient circular limestone well outside the walls of Aram Naharaim.",
            "Silver-bearded Eliezer watching in quiet awe with his hand over his heart.",
        ],
        "torah_meaning": "Parashat Chayei Sara ('The Life of Sarah') teaches that a truly righteous life never ends — Sarah's legacy of Shabbat light, hospitality, and Chesed lives on the moment Rebecca opens her heart at the well.",
        "takeaway": "Go one step beyond what is asked — unprompted kindness to strangers and animals reveals the noblest soul.",
    },
    "/art/toldot-isaac-wells-of-peace-rechovot.jpg": {
        "title": "Toldot — Patriarch Isaac Reopening Abraham's Wells & Choosing Peace (Rechovot)",
        "verse_anchor": "Genesis 26:12 & 26:18–22 · Ramban & Choosing Peace Over Strife",
        "hotspots": [
            {"x": 38, "y": 50, "icon": "💧", "label": "Reopening Abraham's Wells (Gen 26:18)", "detail": "Instead of abandoning his father's legacy, Isaac patiently cleared away the earth blocking Abraham's old wells and kept their original names — teaching us to uncover the living water inside our heritage!"},
            {"x": 59, "y": 53, "icon": "🕊️", "label": "'Rechovot' — Choosing Peace Over Quarreling (Gen 26:20–22)", "detail": "Twice rivals quarreled over Isaac's wells (Esek & Sitnah); twice Isaac walked away calmly without fighting and dug anew until reaching Rechovot ('Wide Open Spaces — Now G-d Has Made Room for Us!')."},
            {"x": 84, "y": 69, "icon": "🌾", "label": "Hundredfold Blessing & Quiet Steadfastness (Gen 26:12)", "detail": "Surrounded by golden wheat and peaceful flocks drinking at the stone trough, Isaac's quiet perseverance shows that patient integrity outlasts every quarrel and makes the land flourish!"},
        ],
        "visual_details": [
            "Gentle bearded Patriarch Isaac kneeling gratefully beside a restored circular limestone well cupping crystal-clear spring water in his hands.",
            "Two faithful shepherds drawing a brimming wooden bucket on a woven rope beneath sturdy acacia timbers.",
            "Peaceful sheep drinking from the stone trough amid sunlit golden wheat fields and olive hills.",
        ],
        "torah_meaning": "Parashat Toldot ('Generations') celebrates quiet strength: Isaac didn't need dramatic headlines — by faithfully reopening ancestral wells and refusing to sink into petty strife, he built space where everyone could flourish.",
        "takeaway": "Honor your roots by uncovering the living water beneath them — and walk away from pointless quarrels toward wide-open peace.",
    },
    "/art/vayigash-seventy-souls-beersheba-egypt.jpg": {
        "title": "Vayigash — Jacob & the Seventy Souls Departing Beersheba Under Covenant Promise",
        "verse_anchor": "Genesis 46:1–7 & 46:26–27 · Rashi & Midrash Bereishit Rabbah 94:4",
        "hotspots": [
            {"x": 31, "y": 40, "icon": "🌅", "label": "Jacob's Prayer at Beersheba (Al Tira · Gen 46:1–4)", "detail": "Before leaving the Land of Israel, Jacob paused at his father Isaac's well in Beersheba and received Heaven's eternal promise: 'Do not fear going down to Egypt — I Myself will go with you, and I will surely bring you back up!'"},
            {"x": 47, "y": 46, "icon": "👨‍👩‍👧‍👦", "label": "Seventy Souls as One Family (Shiv'im Nefesh · Gen 46:27)", "detail": "Genesis 46:27 counts all seventy souls using the singular Hebrew word 'Nefesh' (one soul) — Rashi teaches that Jacob's family carried unbreakable unity wherever they journeyed."},
            {"x": 75, "y": 55, "icon": "🐪", "label": "Carrying Hope & Cedar Saplings Into Exile (Midrash)", "detail": "Midrash relates that Jacob brought cedar saplings from Beersheba to Egypt — planting future beams of the Mishkan on the very day exile began, proving faith always prepares for redemption!"},
        ],
        "visual_details": [
            "Dignified silver-bearded Patriarch Jacob beside the ancient tamarisk tree, well, and weathered stone altar of Beersheba at rose-gold dawn.",
            "Three bright-eyed young grandchildren peeking out beneath a cozy woven tapestry inside a carved Egyptian cedar traveling wagon.",
            "Jacob's unified extended family, sheep flocks, and pack camels winding peacefully southward across sunlit desert hills.",
        ],
        "torah_meaning": "Even when life leads us into unfamiliar chapters far from home, Parashat Vayigash promises we never walk alone — carrying faith, family unity, and Torah turns any journey into a bridge toward renewal.",
        "takeaway": "Pause to pray before major transitions, hold your family close as one soul, and carry seeds of hope wherever you go.",
    },
    "/art/vayigash-jacob-blessing-pharaoh-nile.jpg": {
        "title": "Vayigash — Elderly Patriarch Jacob Humbly Blessing Pharaoh & Ending the Famine",
        "verse_anchor": "Genesis 47:7–10 · Rashi on the Rising Nile & Kibbud Av",
        "hotspots": [
            {"x": 38, "y": 47, "icon": "🙌", "label": "Jacob Blessing Pharaoh (VaYevarech Yaakov · Gen 47:7, 10)", "detail": "Genesis 47:7 & 10: Jacob blessed Pharaoh both entering and departing — Rashi explains he blessed Pharaoh that the Nile would rise to meet him and end the famine, and the famine immediately broke in Jacob's merit!"},
            {"x": 63, "y": 46, "icon": "👑", "label": "Worldly Monarch Bowing Before Spiritual Dignity", "detail": "Even the ruler of Egypt bowed humbly before a 130-year-old shepherd — proving that true nobility flows from character, faith, and blessing others, never from crowns or wealth."},
            {"x": 91, "y": 58, "icon": "🌊", "label": "The Rising Nile & Joseph Honoring His Father (Kibbud Av)", "detail": "Through the sunlit palace arches the Nile overflows into green banks — while Viceroy Joseph proudly introducing his elderly father models timeless honor for parents (Kibbud Av) at the height of success."},
        ],
        "visual_details": [
            "Silver-bearded 130-year-old Patriarch Jacob leaning lightly on a wooden staff while raising his open right hand in serene spiritual blessing.",
            "Joseph in modest cream-and-gold linen introducing his father with quiet pride as Pharaoh bows humbly with clasped hands.",
            "Warm afternoon sunbeams slanting across limestone columns toward tall arched windows overlooking the rising blue Nile River and green palms.",
        ],
        "torah_meaning": "Rather than feeling small before Egypt's superpower, Jacob entered Pharaoh's palace bringing blessing — showing Jews in every land (including Brussels!) how to walk with quiet dignity and bring blessing to their neighbors.",
        "takeaway": "Carry quiet spiritual dignity wherever you walk — and honor your parents proudly at every height of life.",
    },
    "/art/vayechi-issachar-zebulun-ben-porat-yosef.jpg": {
        "title": "Vayechi — Zebulun & Issachar's Partnership & 'Ben Porat Yosef' by the Spring",
        "verse_anchor": "Genesis 49:13–15 & 49:22 · Rashi on Supporting Torah Study",
        "hotspots": [
            {"x": 24, "y": 55, "icon": "⛵", "label": "Zebulun's Harbor & Partnership (Gen 49:13)", "detail": "Rashi marvels that Jacob blessed merchant Zebulun BEFORE scholar Issachar — because generous partners who sustain Torah learning and synagogues earn an equal half in every single word studied!"},
            {"x": 78, "y": 59, "icon": "📜", "label": "Issachar's Tranquil Tent of Torah (Gen 49:14–15)", "detail": "Together, Issachar and Zebulun formed Judaism's eternal community partnership: honest enterprise and dedicated Torah scholarship uplifting one another as equals."},
            {"x": 58, "y": 51, "icon": "🍇", "label": "'Ben Porat Yosef' — Fruitful Vine by a Spring (Gen 49:22)", "detail": "Like a grapevine rooted beside a clear bubbling spring whose branches reach over the wall, Joseph stayed spiritually rooted and generous across decades in Egypt — overflowing with blessing!"},
        ],
        "visual_details": [
            "Cream-sailed ancient merchant ships of Tribe Zebulun moored in a sunlit turquoise Mediterranean bay handing spice sacks and amphorae up the stone quay.",
            "Two serene bearded scholars of Tribe Issachar studying a completely blank cream parchment scroll beneath a sunlit canvas canopy.",
            "A bubbling mountain spring cascading into a stone basin beneath a lush purple grapevine climbing over the garden wall.",
        ],
        "torah_meaning": "Jacob's blessings in Parashat Vayechi show that no single talent builds a community alone — when commerce (Zebulun) and wisdom (Issachar) partner in mutual respect, everyone flourishes like a vine by living water.",
        "takeaway": "Honor both honest work and sacred learning — partnering to support goodness multiplies every blessing.",
    },
    "/art/vayechi-joseph-comforts-brothers-forgiveness.jpg": {
        "title": "Vayechi — Joseph Comforts & Forgives His Brothers (Chazak Sefer Bereshit!)",
        "verse_anchor": "Genesis 50:15–21 · Rashi & Talmud Megillah 16b",
        "hotspots": [
            {"x": 38, "y": 69, "icon": "🤝", "label": "'G-d Meant It for Good' (Al Tira'u · Gen 50:19–20)", "detail": "After Jacob's passing, the brothers feared revenge — Joseph wept at their anxiety and gently lifted them up, proving true greatness uses power to heal and forgive rather than settle scores."},
            {"x": 52, "y": 50, "icon": "💛", "label": "Speaking Tenderly to Their Hearts (Gen 50:21 · Megillah 16b)", "detail": "Rashi cites Talmud Megillah 16b: Joseph reassured his brothers, 'Ten lamps could not put out one lamp — how could one lamp extinguish ten? We are one family forever!'"},
            {"x": 79, "y": 74, "icon": "🍞", "label": "'I Will Sustain You & Your Little Ones!' (Chazak Bereshit!)", "detail": "Laughing children beside woven baskets overflowing with golden bread loaves and figs close the entire Book of Genesis on mercy, family peace, and generosity. Chazak, Chazak, VeNitchazek!"},
        ],
        "visual_details": [
            "Compassionate Joseph in modest ivory-and-gold linen gently clasping and lifting up his worried older brothers inside a sunlit Goshen courtyard.",
            "Relieved brothers looking on in deep peace and healed brotherhood beneath ancient olive and palm trees.",
            "Three laughing young children beside a smiling mother holding baskets overflowing with golden bread loaves, wheat sheaves, and figs.",
        ],
        "torah_meaning": "The Book of Genesis began with brother turning against brother (Cain and Abel) and ends in Parashat Vayechi with complete healing, forgiveness, and Joseph caring tenderly for his brothers' children!",
        "takeaway": "Choose forgiveness over grudges — real strength turns painful history into compassion for the next generation.",
    },
    "/art/shemot-moses-aaron-reunion-horeb.jpg": {
        "title": "Shemot — Aaron & Moses Meeting at Mount Horeb With Pure, Unjealous Joy",
        "verse_anchor": "Exodus 4:14 & 4:27–28 · Rashi on Aaron's Choshen Heart",
        "hotspots": [
            {"x": 50, "y": 50, "icon": "🤝", "label": "Zero Jealousy: 'He Will Rejoice in His Heart!' (Ex 4:14, 27)", "detail": "Older brother Aaron celebrated his younger brother Moses being chosen to lead Israel with 100% genuine joy — Rashi teaches that because his heart held zero envy, Aaron merited wearing the 12-gemstone Choshen over his heart!"},
            {"x": 17, "y": 58, "icon": "👨‍👩‍👦‍👦", "label": "Zipporah & Their Two Sons Journeying Together (Ex 4:20)", "detail": "Moses did not leave his family behind when answering his calling — Zipporah's courage and partnership walked beside him from the very first step toward Israel's redemption."},
            {"x": 59, "y": 18, "icon": "⛰️", "label": "Mount Horeb (Sinai) at Dawn — United Leadership", "detail": "Right at the foot of the Mountain of G-d where Israel will soon receive the Torah, two humble brothers clasp hands in harmony before walking into Egypt to free an enslaved nation."},
        ],
        "visual_details": [
            "Younger Moses holding his plain wooden shepherd's staff and older silver-bearded Aaron in cream-and-sapphire linen clasping right hands face-to-face with radiant smiles.",
            "Zipporah and their two young sons resting peacefully beside a gentle donkey beneath a sunlit desert acacia tree.",
            "Golden sunrise rays streaming across the rose-ochre cliffs of Mount Horeb.",
        ],
        "torah_meaning": "Redemption in Sefer Shemot begins the moment two siblings celebrate each other's success without ego — proving that genuine joy for another person's rise unlocks miracles for an entire people.",
        "takeaway": "Rejoice sincerely when others shine — a generous heart free of envy is worthy of the highest honor.",
    },
    "/art/vaera-four-expressions-redemption.jpg": {
        "title": "Vaera — The Four Expressions of Redemption (Arba Leshonot Geulah) & Four Seder Cups",
        "verse_anchor": "Exodus 6:6–7 · Jerusalem Talmud Pesachim 10:1",
        "hotspots": [
            {"x": 49, "y": 68, "icon": "🍷", "label": "Four Expressions of Redemption & Four Seder Cups (Ex 6:6–7)", "detail": "VeHotzeiti, VeHitzalti, VeGa'alti, VeLakachti — 'I will bring you out, rescue you, redeem you, and take you as My people' — our Sages instituted the Four Cups of Wine at the Passover Seder directly from these four promises in Parashat Vaera!"},
            {"x": 35, "y": 36, "icon": "🕊️", "label": "Moses Speaking Hope Into Exhaustion (Ex 6:6–9)", "detail": "Even when 'Kotzer Ruach' (shortness of breath from crushing labor) made freedom hard to imagine, Moses leaned in eye-to-eye with quiet warmth so every weary soul felt seen and remembered."},
            {"x": 62, "y": 56, "icon": "👨‍👩‍👧‍👦", "label": "Three Generations Holding Onto Freedom (Ex 6:7)", "detail": "Elders, mothers cradling infants, and brick-makers gather around one lamplit table — true redemption begins the moment a tired heart dares to hope again."},
        ],
        "visual_details": [
            "Exactly four gleaming hammered silver goblets filled with ruby grape juice standing beside flatbreads and olive branches on a cream linen cloth.",
            "Bearded Moses gesturing gently with open palms across the lamplit table toward three generations of Hebrew families brightening with quiet hope.",
            "Two warm terracotta oil lamps glowing inside carved limestone niches against deep indigo evening shadows.",
        ],
        "torah_meaning": "Before a single plague strikes Egypt, G-d sends Moses to heal Israel's spirit first with four ascending stages of freedom — lifting a people from physical labor all the way to becoming a treasured covenant nation.",
        "takeaway": "Every great renewal starts before the miracle is visible — speak hope gently into tired hearts.",
    },
    "/art/bo-vehigadeta-levincha-tefillin-heritage.jpg": {
        "title": "Bo — Vehigadeta LeVincha: 'Tell Your Child on That Day' (Tefillin & Living Heritage)",
        "verse_anchor": "Exodus 13:8–16 · Passover Haggadah",
        "hotspots": [
            {"x": 40, "y": 20, "icon": "🟦", "label": "Tefillin Shel Rosh & Shel Yad — Mind & Heart United (Ex 13:9, 16)", "detail": "The Torah introduces the mitzvah of Tefillin right inside the Exodus story: one black leather cube (Shel Rosh) resting high above the hairline and one (Shel Yad) bound on the left arm — turning the memory of freedom into daily action."},
            {"x": 70, "y": 52, "icon": "👨‍👧‍👦", "label": "Vehigadeta LeVincha — 'And You Shall Tell Your Child' (Ex 13:8, 14)", "detail": "When a curious child asks 'Mah Zot — What is this?', a parent answers face-to-face with warmth and wonder — Jewish eternity is passed not by monuments of stone, but from a parent's voice to a child's heart."},
            {"x": 44, "y": 82, "icon": "🫓", "label": "Handmade Round Shmurah Matzah & Bitter Herbs (Ex 13:6–8)", "detail": "Tactile mitzvot on the family table invite children to touch, taste, and ask questions — keeping the story of Yetziat Mitzrayim vivid in every single generation."},
        ],
        "visual_details": [
            "Bearded father wearing authentic weekday morning black leather Tefillin (Shel Rosh high above the hairline, Shel Yad strapped on the left arm) leaning forward with an open hand.",
            "Two rapt young children — a boy with chin resting in his hands and his younger sister beside him — listening with bright curiosity.",
            "Two crisp round handmade Shmurah Matzot, a terracotta bowl of green bitter herbs, and a simple silver goblet illuminated by golden morning sunlight streaming through an arched limestone window.",
        ],
        "torah_meaning": "Parashat Bo concludes the Exodus not with a victory parade, but with a parent teaching a child at the kitchen table and binding Tefillin each morning — showing that real freedom endures only when we live it and share it.",
        "takeaway": "Welcome every question from the next generation — a joyful story told at home outlives every empire.",
    },
    "/art/beshalach-elim-twelve-springs-seventy-palms.jpg": {
        "title": "Beshalach — The Sweetened Waters of Marah & the Oasis of Elim (12 Springs & 70 Date Palms)",
        "verse_anchor": "Exodus 15:25–27 · Rashi & Mechilta on Elim",
        "hotspots": [
            {"x": 34, "y": 58, "icon": "🌿", "label": "Moses & the Sweetened Waters of Marah (Ex 15:25–26)", "detail": "When Israel reached the bitter waters of Marah, G-d showed Moses a branch to cast into the water and sweeten it — declaring 'Ki Ani Hashem Rofecha' ('I am G-d your Healer') and teaching that Torah sweetens life's hardest moments."},
            {"x": 52, "y": 78, "icon": "💧", "label": "Twelve Springs for the Twelve Tribes (Ex 15:27)", "detail": "At Elim Israel found twelve fresh springs of water — Rashi teaches they corresponded to the Twelve Tribes of Israel, so every single family could draw abundance without crowding or strife."},
            {"x": 68, "y": 26, "icon": "🌴", "label": "Seventy Date Palms for the Seventy Elders (Ex 15:27)", "detail": "Seventy towering date palms heavy with sweet fruit shaded Israel's encampment — symbolizing the Seventy Elders (Sanhedrin) whose wisdom shelters the entire community."},
        ],
        "visual_details": [
            "Humble bearded Moses standing beside cascading turquoise-sapphire limestone springs with his plain wooden staff.",
            "Modestly dressed Israelite families filling terracotta water jars along the sunlit banks of interconnected desert pools.",
            "Lush grove of tall date-palm trees laden with golden-amber date clusters sheltering woven desert tents beneath rose-ochre Sinai cliffs.",
        ],
        "torah_meaning": "Immediately after crossing the Sea of Reeds, G-d guides Israel through both Marah (bitterness healed into sweetness) and Elim (12 springs and 70 palms) — preparing their hearts to trust Providence in every season before Mount Sinai.",
        "takeaway": "What feels bitter today can become a spring of healing tomorrow — pause at every oasis and give thanks.",
    },
    "/art/yitro-jethro-moses-reunion-meal.jpg": {
        "title": "Yitro — Vayishma Yitro: Moses Honoring Jethro, Family Reunion & Breaking Bread With the Elders",
        "verse_anchor": "Exodus 18:1–12 · Rashi on Vayishma Yitro & Kibbud Av",
        "hotspots": [
            {"x": 52, "y": 50, "icon": "🤝", "label": "Moses Walking Out to Honor Jethro (Ex 18:7)", "detail": "Even as leader of 600,000 people, Moses personally stepped out of camp, bowed low, and warmly clasped the hand of his elderly father-in-law Jethro — teaching that true greatness always shows humility and honor to elders and seekers."},
            {"x": 17, "y": 58, "icon": "👨‍👩‍👦‍👦", "label": "Zipporah, Gershom & Eliezer Reunited (Ex 18:2–6)", "detail": "Jethro lovingly escorted Moses' wife Zipporah and their two young sons Gershom ('stranger in a strange land') and Eliezer ('G-d is my help') back into the camp — uniting devoted family life with public service."},
            {"x": 84, "y": 72, "icon": "🫓", "label": "Aaron & the Elders Breaking Bread Together (Ex 18:12)", "detail": "Aaron and all the Elders of Israel gathered with Jethro for a joyful meal of bread, olives, and dates before G-d — showing that Torah hospitality (Hachnasat Orchim) welcomes every sincere heart before Mount Sinai."},
        ],
        "visual_details": [
            "Humble bearded Moses bowing warmly to clasp hands with elderly silver-bearded Jethro holding a desert staff.",
            "Smiling Zipporah with her arms tenderly around young Gershom and Eliezer beside a resting desert camel.",
            "Aaron and the silver-bearded Elders extending welcoming hands beneath an open linen canopy beside a wooden table of flatbreads, dates, olives, and terracotta pitchers.",
        ],
        "torah_meaning": "The Parashah of the Ten Commandments is named after Jethro — a Midianite seeker who heard of Israel's miracles and refused to stay indifferent — because Torah belongs to everyone who listens with an open heart.",
        "takeaway": "Honor family and elders with humility, and welcome every seeker to your table with warmth.",
    },
    "/art/yitro-kingdom-of-priests-eagles-wings.jpg": {
        "title": "Yitro — A Kingdom of Priests & a Holy Nation · 'I Bore You on Eagles' Wings'",
        "verse_anchor": "Exodus 19:3–8 · Rashi on Beit Yaakov & Eagles' Wings",
        "hotspots": [
            {"x": 64, "y": 15, "icon": "🦅", "label": "'I Bore You on Eagles' Wings' (Ex 19:4)", "detail": "Rashi explains why the Torah chooses the eagle: every other bird carries its young beneath its talons, whereas the eagle lifts its children safely on top of its own wings — shielding Israel with fearless tenderness."},
            {"x": 56, "y": 66, "icon": "👩‍👧‍👦", "label": "Spoken to the Women First — 'Beit Yaakov' (Ex 19:3)", "detail": "Rashi teaches that 'House of Jacob' refers to the women of Israel, whom Moses addressed FIRST in gentle words — honoring mothers and daughters as the living foundation of Torah across generations."},
            {"x": 31, "y": 50, "icon": "🤝", "label": "Kingdom of Priests & One United Voice (Ex 19:6–8)", "detail": "Moses conveys Heaven's covenant invitation ('Mamlechet Kohanim VeGoy Kadosh'), and women, men, elders, and children answer together in harmony: 'All that G-d has spoken we will do!'"},
        ],
        "visual_details": [
            "Single majestic golden desert eagle soaring peacefully across the warm dawn sky above the sunlit cliffs of Mount Sinai.",
            "Humble bearded Moses standing on a natural limestone ledge gesturing warmly toward the front row of Israelite mothers, children, women, men, and silver-bearded elders.",
            "Peaceful desert tents of Israel nestled across the valley floor before the Giving of the Torah.",
        ],
        "torah_meaning": "Before a single commandment is spoken at Sinai, G-d asks for Israel's willing partnership — calling every single Jew to live as a 'Kingdom of Priests', bringing quiet holiness, dignity, and light into everyday life.",
        "takeaway": "Holiness is not reserved for a select few — every person and every home is called to shine.",
    },
    "/art/mishpatim-naaseh-venishma-covenant-sinai.jpg": {
        "title": "Mishpatim — Na'aseh VeNishma: The Sinai Covenant & Twelve Standing Stone Pillars",
        "verse_anchor": "Exodus 24:4–10 · Talmud Shabbat 88a",
        "hotspots": [
            {"x": 29, "y": 47, "icon": "📜", "label": "Moses Reading the Book of the Covenant (Sefer HaBrit · Ex 24:4, 7)", "detail": "Standing beside an unhewn limestone altar untouched by iron, Moses reads the Torah's laws of justice, honesty, and compassion aloud so every single member of Israel hears the covenant firsthand."},
            {"x": 61, "y": 50, "icon": "🪨", "label": "Twelve Unhewn Stone Pillars for the Twelve Tribes (Ex 24:4)", "detail": "Moses erected exactly twelve standing stone pillars (Shteim Esreh Matzevah) in a crescent at the foot of Mount Sinai — honoring every tribe's distinct contribution inside one eternal covenant."},
            {"x": 72, "y": 74, "icon": "🙌", "label": "'Na'aseh VeNishma!' — We Will Do & We Will Understand (Ex 24:7)", "detail": "The Talmud (Shabbat 88a) marvels that Israel placed 'Na'aseh' (action) BEFORE 'Nishma' (understanding) — proving that wholehearted love and righteous deeds open the deepest doors of wisdom."},
        ],
        "visual_details": [
            "Bearded Moses holding an unrolled plain parchment scroll beside an unhewn desert-limestone altar at sunrise.",
            "Exactly twelve natural unhewn limestone standing pillars rising in a serene arc along the foot of Mount Sinai.",
            "Elders, women, fathers, and children lifting open hands together beneath a crystal-clear sapphire-and-gold morning sky (evoking Livnat HaSapir, Ex 24:10).",
        ],
        "torah_meaning": "Parashat Mishpatim unites everyday civil ethics (honest trade, kindness to the vulnerable, helping a rival) with the highest spiritual oath in Jewish history: Na'aseh VeNishma — holiness lives in what we actually do.",
        "takeaway": "Don't wait until every question is solved to do good — act with love first, and deeper understanding will follow.",
    },
    "/art/mishpatim-shulchan-aruch-dignity-table.jpg": {
        "title": "Mishpatim — 'KeShulchan Aruch' (Like a Set Table): Worker Dignity, Honest Scales & Honoring Parents",
        "verse_anchor": "Exodus 21:1–6, 15–17 · Rashi on Ex 21:1 · Talmud Kiddushin 20a",
        "hotspots": [
            {"x": 26, "y": 49, "icon": "🤝", "label": "Equal Dignity for Every Worker (Ex 21:2–6 · Kiddushin 20a)", "detail": "The very first civil law after Mount Sinai protects the dignity and freedom of a worker — the Talmud teaches a homeowner must share the exact same food and respect with his laborer as with his own family."},
            {"x": 75, "y": 69, "icon": "⚖️", "label": "'KeShulchan Aruch' — Torah Law Like a Set Table (Rashi · Ex 21:1)", "detail": "Rashi explains 'Which you shall set before them': Moses laid out every civil law as clearly and accessibly as a prepared family table (Shulchan Aruch), anchored by honest weights and fair dealings."},
            {"x": 76, "y": 42, "icon": "👨‍👩‍👧‍👦", "label": "Honoring Father, Mother & Elders (Ex 21:15–17)", "detail": "A devoted son and daughter tenderly guide their elderly father and smiling mother to the honored seats — Torah justice begins inside the warmth and respect of the family home."},
        ],
        "visual_details": [
            "Compassionate bearded householder warmly inviting a humble laborer with his harvest basket to sit as an equal brother at the table.",
            "Rustic cedar table laid cleanly with cream linen, flatbreads, olives, figs, identical clay vessels for every guest, and a gleaming brass balance scale.",
            "Devoted son and daughter guiding their silver-haired parents to the seat of honor beside a sunlit limestone archway.",
        ],
        "torah_meaning": "Immediately following the thunder of Mount Sinai, Parashat Mishpatim opens with everyday human dignity — proving that true spirituality is measured by how kindly we treat workers, elders, and neighbors.",
        "takeaway": "Set a table where every person is treated with equal dignity — holiness lives in daily kindness.",
    },
    "/art/mishpatim-shemittah-shalosh-regalim-bikkurim.jpg": {
        "title": "Mishpatim — Shemittah Open-Gate Sharing, Sabbath Rest for Animals & Joyful First Fruits",
        "verse_anchor": "Exodus 23:10–19 · Sabbatical Year, Shabbat & Three Festivals",
        "hotspots": [
            {"x": 34, "y": 54, "icon": "🌿", "label": "Open Orchard Gate of Shemittah (Ex 23:10–11)", "detail": "Every seventh year, landowners swung their gates wide open so neighbors in need — and even wild gazelles of the field — could share the harvest freely, remembering that the earth belongs to G-d."},
            {"x": 65, "y": 84, "icon": "🍇", "label": "Joyful First Fruits (Bikkurim) & Three Festivals (Ex 23:14–19)", "detail": "A smiling father and daughter pack a woven basket of pomegranates, grapes, figs, wheat, and olives to celebrate Pesach, Shavuot, and Sukkot in gratitude at Jerusalem."},
            {"x": 86, "y": 63, "icon": "🕊️", "label": "Sabbath Rest for Every Living Creature (Ex 23:12)", "detail": "An unburdened gray donkey rests peacefully beneath the cool olive shade — Torah compassion extends Shabbat peace even to animals and hired workers."},
        ],
        "visual_details": [
            "Smiling elder swinging open a wooden orchard gate to welcome a mother and child, with a gentle wild gazelle grazing peacefully beside the stone terrace.",
            "Joyful father and young daughter filling a woven basket with pomegranates, indigo grapes, golden wheat, figs, and olive branches.",
            "Unburdened gray donkey resting calmly in the shade of an ancient olive tree, with sunlit limestone walls of Jerusalem gleaming on the distant ridge.",
        ],
        "torah_meaning": "Parashat Mishpatim weaves generosity, ecological rest (Shemittah), animal kindness (Shabbat), and joyful festival gratitude (Shalosh Regalim) into one living rhythm of freedom.",
        "takeaway": "Open your gate to share what you have, rest with compassion, and celebrate life's first fruits with joy.",
    },
    "/art/mishpatim-city-gate-healing-safeguard.jpg": {
        "title": "Mishpatim — 'Verapo Yerapei' (Duty to Heal), City-Gate Peace & Covering the Open Pit",
        "verse_anchor": "Exodus 21:18–36 · Talmud Bava Kamma 85a",
        "hotspots": [
            {"x": 25, "y": 63, "icon": "🩹", "label": "'Verapo Yerapei' — Sacred Mitzvah to Heal (Ex 21:19)", "detail": "From 'He shall surely provide for his healing', the Talmud (Bava Kamma 85a) derives the physician's sacred license and duty to heal — paired with caring personally for an injured neighbor's recovery."},
            {"x": 54, "y": 48, "icon": "⚖️", "label": "Wise Elders & Fair Restitution at the City Gate (Ex 21:22–25)", "detail": "Seated beneath the sunlit limestone gate arch, impartial elders guide two neighbors from conflict to honest restitution and a sincere handshake of peace."},
            {"x": 76, "y": 74, "icon": "🛡️", "label": "Covering the Open Pit — Proactive Safety (Bor · Ex 21:33–34)", "detail": "Two responsible neighbors fit heavy cedar planks securely over an open courtyard cistern BEFORE a gentle ox or passing child can stumble — Torah ethics prevent harm before it happens."},
        ],
        "visual_details": [
            "Gentle village physician wrapping clean white linen around a neighbor's forearm beside a terracotta vial of olive-oil balm while a caring friend looks on.",
            "Silver-bearded elders seated beneath a limestone city-gate arch mediating as two neighbors clasp hands in peaceful settlement.",
            "Two attentive men fitting sturdy cedar planks across a round stone cistern while a child leads a calm brown ox safely past.",
        ],
        "torah_meaning": "Jewish civil law in Parashat Mishpatim isn't cold courtroom penalties — it builds a society where every citizen prevents danger, funds complete healing, and restores broken relationships.",
        "takeaway": "Guard your neighbor's safety before an accident happens, and always step forward to heal and reconcile.",
    },
    "/art/mishpatim-faithful-guardian-stewardship.jpg": {
        "title": "Mishpatim — Faithful Guardianship (Shomrim) & Caring for a Neighbor's Harvest",
        "verse_anchor": "Exodus 22:4–14 · Four Guardians (Shomrim) & Field Ethics",
        "hotspots": [
            {"x": 35, "y": 60, "icon": "🧰", "label": "Faithful Guardianship — Returning Entrusted Trust (Ex 22:6–14)", "detail": "An honest guardian returns a neighbor's carved cedar chest with every silver vessel and linen fold completely intact — Torah defines four levels of guardianship (Shomrim) rooted in sacred trustworthiness."},
            {"x": 78, "y": 62, "icon": "🐑", "label": "Guarding a Neighbor's Vineyard & Field (Ex 22:4)", "detail": "A watchful young shepherd gently guides his sheep along the stacked-stone boundary wall so not a single vine or stalk of his neighbor's field is nibbled."},
            {"x": 84, "y": 32, "icon": "🌾", "label": "Protecting Stacked Harvest Sheaves (Gadish · Ex 22:5)", "detail": "Golden stacked sheaves stand safe across the sunlit hills — Torah teaches that protecting a neighbor's property and hard-earned harvest is every citizen's duty."},
        ],
        "visual_details": [
            "Bearded guardian standing by a sunlit limestone porch handing back an open carved cedar chest containing untouched silver and folded linen to a grateful returning traveler.",
            "Watchful young shepherd with a wooden crook gently turning white sheep back along a stone boundary wall beside green grapevines and golden wheat.",
            "Intact stacked golden wheat sheaves glowing across terraced Judean hills under warm harvest sunlight.",
        ],
        "torah_meaning": "When a community treats a neighbor's belongings, fields, and trust as carefully as its own, suspicion fades and genuine brotherhood flourishes.",
        "takeaway": "Guard what someone entrusts to you even more carefully than your own — trustworthiness builds peaceful communities.",
    },
    "/art/terumah-courtyard-altar-linen-hangings.jpg": {
        "title": "Terumah — Mishkan Courtyard: Copper Altar, Stepless Ramp & Silver-Hooked Linen Hangings",
        "verse_anchor": "Exodus 27:1–19 · Exodus 20:23 · Architecture of the Courtyard",
        "hotspots": [
            {"x": 42, "y": 69, "icon": "🔶", "label": "Copper Altar (Mizbeach HaNechoshet) & Stepless Ramp (Ex 27:1–8)", "detail": "Crafted of acacia wood clad in burnished copper with four corner horns, carrying poles, and clean copper utensils — approached ONLY by a smooth inclined ramp (Kevesh, Ex 20:23) to uphold dignity and modesty."},
            {"x": 14, "y": 53, "icon": "🧵", "label": "Eastern Courtyard Gate Screen — Tekhelet, Purple & Crimson (Ex 27:16)", "detail": "Twenty cubits wide in sky-blue, royal purple, crimson, and fine twined linen, this joyful geometric tapestry welcomed every tribe of Israel into the shared courtyard of the Sanctuary."},
            {"x": 92, "y": 46, "icon": "🏛️", "label": "Silver-Hooked Linen Hangings & Copper Bases (Ex 27:9–18)", "detail": "Crisp white linen curtains suspended from gleaming silver hooks and silver-banded pillars anchored in solid cast-copper sockets — turning raw desert sand into a serene, ordered house of peace."},
        ],
        "visual_details": [
            "Square hammered-copper Courtyard Altar with four corner horns, decorative grating band, carrying poles, smooth stepless ramp, and clean copper basins, shovels, and tongs.",
            "Geometric woven Eastern Courtyard Gate screen in Tekhelet sky-blue, royal purple, crimson, and ivory.",
            "Colonnade of white twined-linen courtyard hangings hung from silver hooks atop pillars set in cast-copper bases, framing the serene Mishkan tent sanctuary.",
        ],
        "torah_meaning": "Even the outermost courtyard of the Mishkan combines strength (copper bases), clarity (white linen), beauty (Tekhelet & crimson), and dignity (the stepless ramp) — showing that every detail of sacred space reflects inner character.",
        "takeaway": "Build beauty, order, and dignity into the outer courtyard of your life so peace feels welcome inside.",
    },
    "/art/ki-tisa-ohel-moed-seekers-joshua.jpg": {
        "title": "Ki Tisa — The Tent of Meeting Outside the Camp, Every Seeker of G-d & Young Joshua",
        "verse_anchor": "Exodus 33:7–11 · Rashi on Kol Mevakesh Hashem & Joshua's Devotion",
        "hotspots": [
            {"x": 52, "y": 36, "icon": "☁️", "label": "Pillar of Cloud at the Tent of Meeting (Amud HaAnan · Ex 33:9)", "detail": "Moses pitched the humble Tent of Meeting outside the camp so every sincere heart seeking closeness could walk out and reconnect — as Moses entered, the serene Pillar of Cloud descended at the doorway."},
            {"x": 41, "y": 60, "icon": "🕊️", "label": "Young Joshua — 'Never Departed From Inside the Tent' (Ex 33:11)", "detail": "Joshua son of Nun lovingly stayed behind to straighten the benches and care for Moses' house of study — our Sages teach that humble, steady devotion without seeking fame prepared him to lead all Israel."},
            {"x": 79, "y": 78, "icon": "👨‍👩‍👦", "label": "'Kol Mevakesh Hashem' — Seekers Watching in Reverence (Ex 33:7–8)", "detail": "Fathers, mothers, and children stood respectfully at their tent doors watching Moses walk toward the Tent — proving that sincere longing (teshuvah) always opens the path back to closeness."},
        ],
        "visual_details": [
            "Simple cream-linen Tent of Meeting pitched on a sunlit Sinai limestone rise beside a serene vertical column of sunlit desert cloud.",
            "Humble Moses walking respectfully with his wooden staff while young Joshua lovingly arranges benches and terracotta pitchers inside the open tent.",
            "Israelite families standing together at the entrances of their camp tents looking peacefully toward the Tent of Meeting.",
        ],
        "torah_meaning": "After a moment of fracture, Parashat Ki Tisa teaches how healing begins: Moses pitches an open Tent for every seeker, Joshua tends it with quiet faithfulness, and the people rise in reverence to return.",
        "takeaway": "Never underestimate quiet faithfulness — showing up humbly to care for a house of learning transforms a generation.",
    },
    "/art/vayechi-joseph-pakod-yifkod-chazak.jpg": {
        "title": "Vayechi — Joseph's Fourth Generation, 'Pakod Yifkod' & Chazak Chazak VeNitchazek!",
        "verse_anchor": "Genesis 50:22–26 · Finale of Sefer Bereishit (Book of Genesis)",
        "hotspots": [
            {"x": 26, "y": 63, "icon": "👨‍👧‍👦", "label": "Four Generations — Children of Machir on Joseph's Knees (Gen 50:23)", "detail": "Joseph lived 110 years in peace and merited cradling his great-grandchildren on his lap — teaching that a righteous legacy shines brightest when passed lovingly to the youngest generation."},
            {"x": 52, "y": 51, "icon": "🤝", "label": "'Pakod Yifkod' — The Secret Password of Redemption (Gen 50:24–25)", "detail": "Clasping his family's hands, Joseph entrusted Israel with the sacred double phrase 'Pakod Yifkod Elokim Etchem' ('G-d will surely remember you') — the very sign that verified Moses' mission generations later!"},
            {"x": 51, "y": 24, "icon": "🌅", "label": "Road Home to Israel & 'Chazak Chazak VeNitchazek!' (Gen 50:24–26)", "detail": "Through the sunlit limestone arch winds the golden road home to the Land of Israel — as we complete the entire Book of Genesis, the congregation rises and calls out: 'Be strong, be strong, and may we be strengthened!'"},
        ],
        "visual_details": [
            "Elderly silver-bearded Joseph in cream-and-sapphire robes cradling his young great-grandchildren beside his cedar chair.",
            "Joseph clasping hands across the sunlit courtyard with his gathered brothers, mothers, and children receiving the promise of future redemption.",
            "Golden afternoon light pouring through an arched stone portal onto a palm-lined road leading homeward toward the hills of Canaan.",
        ],
        "torah_meaning": "Sefer Bereishit closes not in sorrow, but in generational love, total family reconciliation, and unshakable faith that G-d will remember His people and bring them home.",
        "takeaway": "Pass hope forward to the next generation — Chazak, Chazak, VeNitchazek!",
    },
    "/art/vayikra-ashrei-humble-leader-accountability.jpg": {
        "title": "Vayikra — 'Ashrei HaDor': Happy Is the Generation Whose Leader Admits a Mistake",
        "verse_anchor": "Leviticus 4:22–26 · Rashi & Talmud Horayot 10b",
        "hotspots": [
            {"x": 33, "y": 36, "icon": "💙", "label": "'Ashrei HaDor' — A Leader Humble Enough to Own Error (Lev 4:22)", "detail": "The Torah introduces a leader's unintentional sin with the word 'Asher' (related to 'Ashrei' — Fortunate!): Rashi teaches 'Happy is the generation whose prince steps down with humility to admit a mistake!'"},
            {"x": 68, "y": 61, "icon": "⚖️", "label": "Elders & Community Listening With Renewed Trust (Lev 4:13–26)", "detail": "Wise silver-bearded elders seated around the open scroll listen with quiet dignity — when leaders choose honest accountability over ego, trust across the entire community deepens."},
            {"x": 56, "y": 54, "icon": "🧒", "label": "Teaching the Next Generation by Living Example (Lev 4:22)", "detail": "A young boy and Israelite families watch closely — children learn courage and honesty by seeing respected adults step forward and take responsibility."},
        ],
        "visual_details": [
            "Dignified tribal leader in sapphire-and-cream linen stepping down from his empty carved chair with one hand sincerely over his heart.",
            "Three silver-bearded elders at a plain wooden council table holding an open blank parchment scroll in calm deliberation.",
            "Attentive families and a young boy watching with admiration beneath sunlit limestone arches opening toward the white linen Mishkan courtyard.",
        ],
        "torah_meaning": "Parashat Vayikra elevates personal accountability from shame into noble strength — showing that genuine leadership is proven not by pretending perfection, but by owning mistakes transparently.",
        "takeaway": "Own your mistakes quickly and humbly — honest accountability earns deeper respect than pretending never to err.",
    },
    "/art/tazria-kohen-compassion-reflection.jpg": {
        "title": "Tazria — The Kohen's Compassionate Gaze, Quiet Reflection & Judging Favorably",
        "verse_anchor": "Leviticus 13:2 · Pirkei Avot 1:6, 1:12 · Chassidus on Ahavat Yisrael",
        "hotspots": [
            {"x": 34, "y": 50, "icon": "🕊️", "label": "The Kohen's Compassionate Gaze (Ohev Shalom · Lev 13:2)", "detail": "Why must every spiritual diagnosis go specifically to a Kohen — descendant of Aaron who loved and pursued peace? Because only eyes filled with genuine love, patience, and favorable judgment (Dan LeKaf Zechut) can guide true healing."},
            {"x": 78, "y": 78, "icon": "💧", "label": "Mirror-Still Water & Lilies — Quiet Reflection (Cheshbon HaNefesh)", "detail": "A clear courtyard basin reflecting the golden sunrise sky reminds us that honest, gentle self-reflection — never harsh self-criticism — restores inner clarity and renewal."},
            {"x": 79, "y": 47, "icon": "🤝", "label": "Restoring Warm Fellowship (Ahavat Yisrael)", "detail": "Two neighbors greet each other warmly along the sunlit olive path — Parashat Tazria teaches that guarding kind speech and welcoming others back with dignity heals the whole community."},
        ],
        "visual_details": [
            "Silver-bearded Kohen in pure white linen seated beneath an ancient olive tree listening warmly to a thoughtful neighbor with his hand over his heart.",
            "Mirror-still limestone water basin reflecting sunrise clouds, bordered by blooming white courtyard lilies.",
            "Two smiling neighbors clasping hands warmly along a sunlit Judean terrace pathway.",
        ],
        "torah_meaning": "The Torah entrusts spiritual care exclusively to the children of Aaron — teaching that before anyone points out a flaw, their heart must overflow with love, patience, and the desire to see the other person shine.",
        "takeaway": "Look at others through Aaron's eyes of peace — gentle empathy heals far deeper than harsh judgment.",
    },
    "/art/metzora-hidden-treasures-land-israel.jpg": {
        "title": "Metzora — Rashi's Hidden Treasures in the Stones & Rebuilding a Bright New Home",
        "verse_anchor": "Leviticus 14:33–45 · Rashi on Lev 14:34 (Besorah Tovah)",
        "hotspots": [
            {"x": 22, "y": 69, "icon": "✨", "label": "Rashi's Hidden Treasure in the Stones (Lev 14:34)", "detail": "Rashi calls this passage 'good tidings for Israel': ancient residents had hidden gold inside stone walls, so taking down weathered masonry led homeowners straight to unexpected blessings waiting inside!"},
            {"x": 52, "y": 44, "icon": "👨‍👩‍👦", "label": "Joyful Discovery Together as a Family (Lev 14:34)", "detail": "A smiling father, mother, and young boy share the surprise together — Chassidus teaches that even apparent setbacks carry concealed goodness waiting for eyes of faith."},
            {"x": 86, "y": 50, "icon": "🏛️", "label": "Rebuilding a Brighter, Stronger Home (Lev 14:42)", "detail": "Freshly dressed limestone blocks, cedar beams, plumb-line, and trowel stand ready beside a rising sunlit archway — turning disruption into renewal."},
        ],
        "visual_details": [
            "Open weathered cedar box brimming with gleaming gold coins beside a terracotta jar inside a hollow limestone wall cavity.",
            "Beaming Israelite father, wide-eyed young son, and smiling mother sharing the unexpected discovery together.",
            "Freshly hewn golden limestone archway, mason's trowel, plumb-line, and clean cedar planks overlooking sunlit Judean olive terraces.",
        ],
        "torah_meaning": "Parashat Metzora reveals a profound spiritual secret: sometimes what feels like an interruption or demolition in life is actually clearing away old walls so we can uncover hidden blessings and rebuild stronger.",
        "takeaway": "Look for the hidden treasure inside every setback — renewal often begins right where an old wall comes down.",
    },
    "/art/kedoshim-planting-trees-generations-neta-revai.jpg": {
        "title": "Kedoshim — Planting Fruit Trees for Future Generations (Orlah & Neta Revai)",
        "verse_anchor": "Leviticus 19:23–25 · Midrash Vayikra Rabbah 25:5 · Talmud Taanit 23a",
        "hotspots": [
            {"x": 39, "y": 58, "icon": "🌱", "label": "Planting for Future Generations (Lev 19:23 · Vayikra Rabbah 25:5)", "detail": "A smiling grandfather steadies a young sapling while his grandson presses earth around its roots and his granddaughter pours sparkling water — embodying the timeless Jewish oath: 'Just as my ancestors planted for me, so I plant for my children!'"},
            {"x": 82, "y": 78, "icon": "🍇", "label": "Fourth-Year Joyful Fruit — Neta Revai (Lev 19:24–25)", "detail": "After three patient years of growth (Orlah), the fourth year's harvest of pomegranates and figs is celebrated with gratitude and praise — teaching patience, stewardship, and joyful thanksgiving."},
            {"x": 68, "y": 18, "icon": "🏛️", "label": "Sunlit Walls of Jerusalem on the Horizon (Lev 19:24)", "detail": "Families carried their fourth-year Neta Revai fruit up to Jerusalem to rejoice together before G-d, turning agriculture into sacred celebration."},
        ],
        "visual_details": [
            "Silver-bearded grandfather kneeling beside freshly turned soil holding a tender sapling while his grandson and granddaughter plant and water it together.",
            "Woven reed basket overflowing with ruby pomegranates and purple figs beneath mature sunlit fruit trees.",
            "Terraced Judean olive groves winding gently toward the golden limestone walls of Jerusalem.",
        ],
        "torah_meaning": "In the heart of Parashat Kedoshim, the Torah commands us to plant fruit trees the moment we enter the Land — teaching that true holiness builds patiently for generations we may never even meet.",
        "takeaway": "Plant seeds of kindness, Torah, and beauty today whose shade will bless future generations.",
    },
    "/art/behar-sixth-year-triple-harvest-trust.jpg": {
        "title": "Behar — The Sixth-Year Triple Harvest & Trusting Heaven's Blessing (Bitachon)",
        "verse_anchor": "Leviticus 25:18–22 · Shemittah & Bitachon (Trust in Providence)",
        "hotspots": [
            {"x": 50, "y": 74, "icon": "🌾", "label": "Three Years of Blessing in One Harvest (Lev 25:20–21)", "detail": "When Israel asked 'What shall we eat in the seventh year?', G-d promised: 'I will command My blessing in the sixth year, and it shall yield a crop for THREE years!' — depicted in three overflowing baskets of wheat, grapes, figs, and olive oil."},
            {"x": 47, "y": 38, "icon": "🙏", "label": "Bitachon & Family Gratitude (Lev 25:20–22)", "detail": "Grateful parents and smiling children carrying sheaves rejoice together — trusting Heaven transforms anxious 'what if?' worries into serene peace and generosity."},
            {"x": 82, "y": 40, "icon": "🌿", "label": "Dwelling Upon the Land in Safety (Lev 25:18–19)", "detail": "Sunlit terraced vineyards and olive hills stretch peacefully under golden clouds — honoring G-d's rhythm of work and Sabbatical rest brings lasting serenity."},
        ],
        "visual_details": [
            "Exactly three large overflowing woven harvest baskets filled with golden wheat sheaves, indigo grapes, ripe figs, and terracotta olive-oil amphorae.",
            "Grateful bearded farmer and smiling wife gazing in awe while their two cheerful children carry armloads of golden wheat.",
            "Terraced Judean vineyards and olive orchards glowing under golden afternoon clouds.",
        ],
        "torah_meaning": "Parashat Behar answers life's deepest financial fear with Bitachon: stepping back to keep Shabbat and Shemittah never diminishes sustenance — it invites triple blessing.",
        "takeaway": "Trade anxiety for trust — when you honor G-d's rhythm of rest, blessing finds room to overflow.",
    },
    "/art/behar-avodai-hem-spiritual-liberty.jpg": {
        "title": "Behar — 'For Unto Me Are Israel Servants': True Spiritual Liberty & Jubilee Family Reunion",
        "verse_anchor": "Leviticus 25:47–55 · Talmud Kiddushin 22b",
        "hotspots": [
            {"x": 58, "y": 60, "icon": "👨‍👩‍👧‍👦", "label": "'Ki Li Bnei Yisrael Avadim' — Restored to Family & Freedom (Lev 25:54–55)", "detail": "A jubilant father clasps his wife's hand and hugs his laughing children outside the open courtyard gate — the Torah proclaims every soul belongs solely to G-d, never permanently owned by any human master."},
            {"x": 24, "y": 50, "icon": "🍞", "label": "Generous Redemption & Send-Off (Go'el · Lev 25:48–54)", "detail": "A smiling kinsman and former employer stand beside the wide-open archway offering a clean folded linen cloak and basket of bread and fruit so freedom begins with full dignity."},
            {"x": 80, "y": 19, "icon": "🕊️", "label": "White Doves Rising Into Golden Dawn (Spiritual Liberty)", "detail": "Three white doves lift into warm morning sunbeams over terraced Judean olive hills — symbolizing an unburdened soul free to serve G-d with joy."},
        ],
        "visual_details": [
            "Joyful bearded father kneeling to hug his young daughter and son while clasping his smiling wife's hand outside a sunlit stone gateway.",
            "Elder kinsman and friend smiling beside the open wooden gate holding folded cream linen and a basket of bread and pomegranates.",
            "Three white doves soaring into golden morning sunbeams over sunlit olive-terraced hills.",
        ],
        "torah_meaning": "The Talmud (Kiddushin 22b) derives universal human dignity from Leviticus 25:55: 'They are My servants — and not servants to servants.' True freedom means answering to higher purpose rather than fear or ego.",
        "takeaway": "Guard every person's freedom and dignity — we are created to serve what is highest, never to be diminished.",
    },
    "/art/bechukotai-erchin-sacred-value-every-soul.jpg": {
        "title": "Bechukotai — Erchin: The Intrinsic Sacred Value of Every Human Being",
        "verse_anchor": "Leviticus 27:1–8 · Rashi on Al Pi Asher Tasig Yad HaNoder",
        "hotspots": [
            {"x": 56, "y": 74, "icon": "🪙", "label": "Erchin — Equal Dignity According to One's Means (Lev 27:8)", "detail": "A humble craftsman drops a single modest silver coin into the Sanctuary treasury chest while a kind white-robed Kohen rests an affirming hand on his shoulder — G-d measures the sincerity of the heart, never the size of a purse."},
            {"x": 24, "y": 50, "icon": "🤝", "label": "Elders, Rich & Poor Standing Side-by-Side as Equals (Lev 27:1–7)", "detail": "A silver-haired grandmother and a wealthy sapphire-cloaked elder stand patiently in the same line — before Heaven, every person holds exact, priceless dignity regardless of worldly status."},
            {"x": 74, "y": 56, "icon": "👧", "label": "Sacred Value of Every Child (Lev 27:5–7)", "detail": "A smiling mother guides her bright-eyed son and daughter to place their coins into the treasury — teaching children early that even the youngest soul helps build the Sanctuary."},
        ],
        "visual_details": [
            "Carved cedar Sanctuary treasury chest with brass corners resting on a sunlit limestone table as a humble craftsman and two young children drop in silver coins.",
            "Silver-bearded Kohen in pure white linen resting a warm affirming hand on the craftsman's shoulder.",
            "Dignified grandmother and sapphire-cloaked elder standing together as equals beneath golden morning rays streaming through limestone arches.",
        ],
        "torah_meaning": "Sefer Vayikra closes in Leviticus 27 with Erchin — teaching that human worth is NEVER determined by market price, health, or wealth, but by the Divine spark shining equally in every soul.",
        "takeaway": "See the priceless sacred value in every elder, neighbor, and child — every sincere gift builds the Sanctuary.",
    },
    "/art/bechukotai-threshing-meets-vintage-peace.jpg": {
        "title": "Bechukotai — 'Your Threshing Shall Reach the Grape Harvest' & Peace in the Land",
        "verse_anchor": "Leviticus 26:5–6 · Blessing of Honest Effort & Shalom BaAretz",
        "hotspots": [
            {"x": 28, "y": 48, "icon": "🌾", "label": "Golden Threshing Reaching the Vintage (Dayish · Lev 26:5)", "detail": "Harvesters winnow shimmering golden wheat into brimming sacks as grain blessing lasts unbroken all the way until grape harvest — Rashi teaches that honest toil paired with Torah invites overflowing abundance."},
            {"x": 82, "y": 54, "icon": "🍇", "label": "Continuous Seasonal Abundance — Grape Harvest (Batzir · Lev 26:5)", "detail": "Smiling families gather heavy indigo grape clusters from terraced vines right beside the threshing floor — one season of blessing seamlessly flows into the next."},
            {"x": 62, "y": 78, "icon": "🕊️", "label": "'I Will Grant Peace in the Land' (VeEin Macharid · Lev 26:6)", "detail": "Beneath an ancient olive tree, a serene mother watches over her peacefully sleeping child — Rashi teaches that without peace (Shalom), all material abundance means nothing; with peace, everything blooms."},
        ],
        "visual_details": [
            "Two cheerful harvesters lifting wooden winnowing forks on a sunlit stone threshing floor sending a golden waterfall of wheat into overflowing grain sacks.",
            "Families harvesting lush terraced vineyards heavy with deep indigo grape clusters into woven baskets.",
            "Peaceful mother watching beside bread and figs as her young child naps soundly under a spreading olive tree.",
        ],
        "torah_meaning": "Rashi explains why Leviticus 26:6 promises 'I will grant peace in the Land' right after promising overflowing harvests: peace is the vessel that holds every blessing together.",
        "takeaway": "Pair faithful effort with gratitude, and cherish peace in your home as the crown of every blessing.",
    },
    "/art/bechukotai-land-sabbath-rest-teshuvah.jpg": {
        "title": "Bechukotai — Awakening from Casual Indifference (Keri) & The Land's Sabbatical Rest",
        "verse_anchor": "Leviticus 26:27–38 · Humble Teshuvah & Hidden Mercy Within Admonition",
        "hotspots": [
            {"x": 22, "y": 54, "icon": "🌿", "label": "The Land Resting Its Sabbatical Years (Lev 26:34–35)", "detail": "Fallow limestone terraces and an ancient olive tree sprouting fresh tender shoots evoke the Torah's promise that the Land of Israel rests its missed Sabbaticals while quietly storing vitality for renewal."},
            {"x": 60, "y": 67, "icon": "📜", "label": "Turning from Keri (Chance) to Sincere Teshuvah (Lev 26:27–38)", "detail": "Rambam (Laws of Fasts 1:3) warns against treating life's wake-up calls as mere 'keri' (random coincidence) — the elder places hand over heart beside an unrolled scroll, guiding a younger student into humble reflection and conscious devotion."},
            {"x": 78, "y": 22, "icon": "🌅", "label": "Hidden Mercy Breaking Through the Clouds (Chassidut · Lev 26)", "detail": "The Alter Rebbe and Chabad Chassidut teach that even the solemn admonition of Bechukotai conceals lofty Divine love — golden dawn rays part the slate-gray sky to call Israel back into warmth and peace."},
        ],
        "visual_details": [
            "Weathered stone terraces and an ancient gnarled olive trunk putting forth tender new green shoots and wild blossoms.",
            "Dignified bearded Jewish elder with hand over heart and blank parchment scroll counseling a reflective younger student beside a garden wall.",
            "Radiant golden shafts of dawn sunlight parting heavy slate-gray clouds over the quiet hills of Judea.",
        ],
        "torah_meaning": "Rambam explains that the gravest spiritual hazard in Leviticus 26 is 'keri' — shrugging off hardship as blind accident instead of an invitation to grow, refine our character, and return with an open heart.",
        "takeaway": "Meet life's challenges not with indifference, but with humility, honest reflection, and steady hope for the dawn.",
    },
    "/art/bechukotai-remembering-covenant-exile-hope.jpg": {
        "title": "Bechukotai — 'I Will Remember My Covenant' & Never Forsaken in Exile",
        "verse_anchor": "Leviticus 26:42–45 · VeZacharti Et Beriti & Af Gam Zot Eternal Promise",
        "hotspots": [
            {"x": 23, "y": 56, "icon": "🕯️", "label": "Unbroken Faith in Exile (Af Gam Zot · Lev 26:44)", "detail": "Even beside distant rivers of exile, a family gathers around a single glowing oil lamp holding the wrapped Torah scroll close — fulfilling G-d's oath: 'Even while they are in the land of their enemies, I will neither reject them nor break My covenant with them.'"},
            {"x": 54, "y": 15, "icon": "✨", "label": "Three Stars — Covenant with Jacob, Isaac & Abraham (Lev 26:42)", "detail": "Three radiant stars shine above the twilight clouds, symbolizing why the Torah lists the Patriarchs in reverse order (Jacob, Isaac, Abraham): Rashi teaches that Jacob's merit alone suffices, and if needed, Isaac's and Abraham's eternal merit stand beside us."},
            {"x": 82, "y": 47, "icon": "🌄", "label": "'And the Land I Will Remember' (VeHaAretz Ezkor · Lev 26:42)", "detail": "Across the valley, warm golden dawn illuminates the terraced olive hillsides and stone hilltop city of the Land of Israel — an unbroken promise of homecoming and renewal."},
        ],
        "visual_details": [
            "Father, mother, and young child on a twilight stone parapet holding a damask-wrapped Torah scroll beside a warm brass oil lamp.",
            "Three distinct bright golden stars shining in the deep sapphire sky above parting twilight clouds.",
            "Sunlit terraced olive groves and a peaceful ancient Judean hilltop town bathed in eastern dawn light.",
        ],
        "torah_meaning": "Leviticus 26:44 ('Af Gam Zot' — 'Yet even then') is Israel's timeless charter of survival: no distance or exile can ever sever the covenant between G-d, Torah, and the Jewish people.",
        "takeaway": "Hold your heritage and family warmth close in every season — the eternal covenant shines brightest against the darkest sky.",
    },
    "/art/bechukotai-hekdesh-dedicating-home-field-sanctuary.jpg": {
        "title": "Bechukotai — Hekdesh: Dedicating Homes & Fields to the Sanctuary",
        "verse_anchor": "Leviticus 27:14–16 · Sanctifying Everyday Livelihood & Fair Stewardship",
        "hotspots": [
            {"x": 14, "y": 72, "icon": "🌾", "label": "Sanctifying Home & Ancestral Field (Lev 27:14–16)", "detail": "Golden barley sheaves and olive-oil jars sit beside an arched Judean stone doorway — the Torah teaches that even a home or family field can be elevated into sacred service (Hekdesh)."},
            {"x": 63, "y": 68, "icon": "⚖️", "label": "Fair Assessment by the Kohen (Lev 27:14)", "detail": "Homeowner and white-clad Kohen meet over a brass balance scale and silver shekel weights — whether a house is grand or modest, the Kohen assesses it with dignity and fairness."},
            {"x": 82, "y": 24, "icon": "🏛️", "label": "Sustaining the Sanctuary (Beit HaMikdash · Lev 27)", "detail": "Across the golden valley rises the white-stone Sanctuary — demonstrating how generosity from ordinary homes and fields sustains sacred community life."},
        ],
        "visual_details": [
            "Sunlit ancient Judean stone doorway flanked by woven baskets of golden barley sheaves and clay olive-oil jars.",
            "Bearded homeowner and white-robed Kohen standing respectfully beside a brass balance scale and silver weights on a stone table.",
            "Noble white-stone Sanctuary complex glowing warmly on a distant Judean hilltop.",
        ],
        "torah_meaning": "Leviticus 27 concludes Sefer Vayikra by teaching that holiness does not stay locked inside the Temple — whenever we dedicate a portion of our home, field, or earnings to goodness, everyday life becomes a Sanctuary.",
        "takeaway": "Turn a share of your home, work, and daily blessings into generosity — that is how ordinary life becomes holy.",
    },
    "/art/tazria-garments-of-soul-renewal-linen.jpg": {
        "title": "Tazria — Garments of the Soul: Thought, Speech & Action Renewed in Daylight",
        "verse_anchor": "Leviticus 13:45–52 · Compassionate Inspection & Gentle Spiritual Renewal",
        "hotspots": [
            {"x": 15, "y": 66, "icon": "🧵", "label": "Garments of the Soul — Thought, Speech & Action (Lev 13:47)", "detail": "Folded bolts of pure wool and woven white linen sit beside a copper basin of clear water — Chassidut (Tanya) teaches that our soul's three 'garments' are Thought, Speech, and Action, kept luminous through gentle daily mindfulness."},
            {"x": 52, "y": 68, "icon": "🕊️", "label": "Compassionate Care in Bright Daylight (Lev 13:49–50)", "detail": "A white-robed Kohen and a humble weaver examine a clean ivory linen cloak together in warm morning light — the Torah's laws of spiritual inspection exist solely to heal, restore dignity, and welcome every person back."},
            {"x": 84, "y": 44, "icon": "🌿", "label": "Quiet Reflection & Return to Community (Badad Yeshev · Lev 13:46)", "detail": "Overlooking the peaceful distant camp from a tranquil olive-shaded stone bench, brief solitude allows the heart to appreciate loving fellowship and return with kinder words."},
        ],
        "visual_details": [
            "Neatly folded bolts of natural wool and fine white linen on a carved wooden bench beside a gleaming copper water basin and wooden shuttle.",
            "White-clad Kohen and humble weaver gently holding a spotless ivory linen cloak up to the morning sunlight.",
            "Quiet stone bench beneath an olive tree overlooking a sunlit valley toward the peaceful distant camp and hillside village.",
        ],
        "torah_meaning": "Talmud Arakhin 16b and Chassidic masters explain that Tazria's laws of garments and quiet solitude are a loving school of empathy: when we refine our daily 'garments' of speech and action, community peace flourishes.",
        "takeaway": "Keep the soul's daily garments — thought, speech, and deed — clean, warm, and welcoming to everyone around you.",
    },
    "/art/bamidbar-tribe-of-levi-guardians-mishkan.jpg": {
        "title": "Bamidbar — Tribe of Levi: Guardians of the Mishkan & Counted from One Month Old",
        "verse_anchor": "Numbers 3:5–27 · Gershon, Kehat & Merari Serving Aaron Around the Tabernacle",
        "hotspots": [
            {"x": 21, "y": 52, "icon": "👶", "label": "Counted from One Month Old (Numbers 3:15)", "detail": "Unlike the other tribes counted from age twenty, the Levites are counted from a single month old — teaching that a Jewish child's sacred dignity and connection to Torah begin from the very cradle."},
            {"x": 58, "y": 54, "icon": "🧵", "label": "Three Clans: Gershon, Kehat & Merari (Num 3:17–37)", "detail": "White-robed Aaron welcomes Gershon (crimson & blue curtains), Kehat (sky-blue Tekhelet cloth for wrapping sacred vessels), and Merari (acacia poles & silver sockets) — every family carries an irreplaceable share of holiness."},
            {"x": 86, "y": 52, "icon": "⛺", "label": "Guardians Encamped Around the Mishkan (Num 3:7–8)", "detail": "The Levite tents encircle the white-linen courtyard of the Tent of Meeting in the Sinai wilderness, guarding the Sanctuary day and night for the sake of all Israel."},
        ],
        "visual_details": [
            "Levite parents tenderly holding their swaddled one-month-old infant beside an elder scribe with an unrolled ivory census scroll.",
            "White-robed Aaron greeting the three Levite clan heads holding crimson tapestries, sky-blue Tekhelet cloth, and acacia beams with gleaming silver sockets.",
            "White-linen Mishkan courtyard and woven Tent of Meeting surrounded closely by Levite family tents in the sunlit Sinai valley.",
        ],
        "torah_meaning": "Rambam (Laws of Shemittah 13:13) concludes that anyone from any tribe whose spirit moves them to dedicate their heart to Torah and service shares the noble calling of the Tribe of Levi.",
        "takeaway": "Treasure every child from infancy, and discover the unique contribution only your hands can carry for your community.",
    },
    "/art/chukat-aaron-mount-hor-eleazar-peace.jpg": {
        "title": "Chukat — Mount Hor: Passing the Priestly Mantle to Eleazar & Honoring Aaron",
        "verse_anchor": "Numbers 20:18–29 · Choosing Peace & Passing the Sacred Torch of Leadership",
        "hotspots": [
            {"x": 15, "y": 44, "icon": "🛤️", "label": "Choosing the Peaceful Path Around Edom (Num 20:19–21)", "detail": "Rather than provoking conflict when refused passage, Israel curves peacefully around the sandstone ridges of Edom along the desert highway — honoring restraint and brotherhood."},
            {"x": 52, "y": 41, "icon": "💎", "label": "Passing the Priestly Mantle to Eleazar (Mount Hor · Num 20:25–28)", "detail": "On the sunlit ledge of Mount Hor, serene white-clad Aaron watches with fatherly peace as Moses drapes the sky-blue Me'il robe and twelve-stone Choshen onto Eleazar — ensuring uninterrupted service for Israel."},
            {"x": 80, "y": 76, "icon": "🕊️", "label": "'The Whole House of Israel' Honoring Aaron (Num 20:29)", "detail": "Rashi notes that men, women, and children alike mourned Aaron thirty days — because unlike any judge, Aaron 'loved peace and pursued peace' (Pirkei Avot 1:12), reuniting countless estranged neighbors and spouses."},
        ],
        "visual_details": [
            "Winding golden desert road curving peacefully past the rose-sandstone ridges of Edom.",
            "White-robed Aaron standing serenely beside Moses investing Eleazar in the royal blue Priestly robe and 12-gemstone Choshen breastplate on Mount Hor.",
            "Families of Israel — men, women, and children — standing together near their desert tents with hands over their hearts honoring Aaron.",
        ],
        "torah_meaning": "Hillel teaches in Pirkei Avot 1:12: 'Be among the disciples of Aaron — loving peace, pursuing peace, loving people, and drawing them close to Torah.' True leadership leaves behind harmony and successors ready to serve.",
        "takeaway": "Pursue peace quietly in everyday relationships — that is the legacy the whole community remembers forever.",
    },
    "/art/chukat-zot-hatorah-tent-of-wisdom-arnon.jpg": {
        "title": "Chukat — 'Zot HaTorah' Tent of Wisdom, Valleys of Arnon & The Leaders' Well",
        "verse_anchor": "Numbers 21:14–20 & 19:14 · Wholehearted Torah Devotion & Gratitude for Hidden Miracles",
        "hotspots": [
            {"x": 25, "y": 83, "icon": "📜", "label": "'Zot HaTorah' — Wholehearted Devotion in the Tent of Study (Num 19:14)", "detail": "Talmud Berakhot 63b interprets 'This is the Torah when a person devotes himself in a tent' — wisdom endures when teachers and students lean in together with humility and love."},
            {"x": 50, "y": 52, "icon": "🏞️", "label": "Hidden Miracles of the Valleys of Arnon (Num 21:14–15)", "detail": "Travelers pause in wonder along the golden canyon stream — Rashi teaches that Israel only discovered afterward the unseen miracles that protected them safely through the Arnon valleys."},
            {"x": 84, "y": 76, "icon": "💧", "label": "The Leaders' Well & Living Water of Unity (Be'er · Num 21:16–18)", "detail": "Elders with wooden staffs stand beside joyful families drawing pure water at the bubbling spring — 'the well that the princes dug' symbolizes Torah flowing freely to every home when leaders serve in unity."},
        ],
        "visual_details": [
            "Wise bearded elder and two attentive students seated on a woven rug inside a sunlit desert tent over an unrolled ivory scroll beside a brass oil lamp.",
            "Peaceful travelers gazing upward in gratitude beside a turquoise stream winding between towering golden sandstone cliffs of Arnon.",
            "Two white-bearded elders with wooden staffs watching smiling families draw sparkling water into clay pitchers from a bubbling desert spring.",
        ],
        "torah_meaning": "Parashat Chukat pairs the Tent of Torah with the Valleys of Arnon and the Leaders' Well to teach a timeless truth: gratitude awakens when we pause to notice the quiet miracles carrying us every single day.",
        "takeaway": "Dedicate a quiet corner of your day to learning, and pause to thank Heaven for the unseen kindnesses along your path.",
    },
    "/art/balak-narrow-vineyard-path-humble-speech.jpg": {
        "title": "Balak — The Narrow Vineyard Path, Compassion for Creation & Humbled Speech",
        "verse_anchor": "Numbers 22:24–23:5 · Tza'ar Ba'alei Chaim & Turning Intended Harm into Blessing",
        "hotspots": [
            {"x": 16, "y": 48, "icon": "🍇", "label": "The Narrow Vineyard Lane (Numbers 22:24)", "detail": "Weathered dry-stone vineyard walls line both sides of the narrow hillside path — reminding us that life's sudden obstacles often arrive to slow our haste and turn pride into humble awareness."},
            {"x": 46, "y": 72, "icon": "🕊️", "label": "Compassion for Creation (Tza'ar Ba'alei Chaim · Num 22:32–34)", "detail": "The gentle donkey rests calmly on the sunlit stones as the traveler lowers his empty palms in contrition — the Talmud learns from this dialogue the sacred duty of kindness and gratitude toward every animal that serves us."},
            {"x": 85, "y": 36, "icon": "🌅", "label": "Unseen Guardianship Over Israel's Tents (Num 22:38, 23:5)", "detail": "Golden dawn light breaks softly over Israel's peaceful encampment in the valley below — proving that Heaven guards Israel quietly and transforms intended curses into enduring blessings."},
        ],
        "visual_details": [
            "Sunlit ancient dry-stone vineyard walls draped with lush green grapevines and ripening clusters flanking a narrow stone path.",
            "Calm saddled gray-brown donkey resting peacefully on the paved lane while a humbled, empty-handed bearded traveler pauses in quiet realization.",
            "Golden morning sunbeams illuminating Israel's tranquil valley encampment far beyond the terraced hills.",
        ],
        "torah_meaning": "Parashat Balak teaches two intertwined lessons: treat every living creature with gentleness and gratitude, and remember that our speech is sacred — only words aligned with truth and blessing endure.",
        "takeaway": "When an unexpected obstacle blocks your path, pause in humility and speak only words that lift others up.",
    },
    "/art/balak-gardens-riverside-cedars-star-jacob.jpg": {
        "title": "Balak — Gardens Beside a River, Cedars Beside Water & The Star of Jacob",
        "verse_anchor": "Numbers 24:6–17 · Flourishing Homes, Living Roots & Darach Kochav MiYaakov",
        "hotspots": [
            {"x": 19, "y": 61, "icon": "🌴", "label": "'Like Palm-Groves & Gardens Beside a River' (Num 24:6)", "detail": "Blooming gardens, date palms, and peaceful linen tents rise along sunlit stone terraces — the Talmud (Sanhedrin 105b) teaches that Balaam's blessing became the enduring synagogues and study halls of Israel."},
            {"x": 55, "y": 68, "icon": "🌲", "label": "'Like Cedars Beside the Water' (Num 24:6–7)", "detail": "Deeply rooted ancient cedars drink directly from crystal-clear flowing waters — Rashi and the Sages compare a Jew anchored in Torah to a cedar planted beside a river: no storm can uproot it."},
            {"x": 84, "y": 14, "icon": "⭐", "label": "'A Star Shall Step Forth from Jacob' (Darach Kochav MiYaakov · Num 24:17)", "detail": "A single luminous morning star shines over the quiet hills at dawn — Rambam (Laws of Kings 11:1) cites this verse as the Torah's timeless promise of universal peace, wisdom, and redemption."},
        ],
        "visual_details": [
            "Flowering riverside gardens, date palms, stone terraces, and cream-linen tents where modest families stroll peacefully.",
            "Two majestic ancient cedar trees with deep roots drinking directly from a shimmering sapphire-emerald river.",
            "One single brilliant golden morning star shining in the deep sapphire sky above rose-gold dawn clouds.",
        ],
        "torah_meaning": "Out of words originally hired to curse, Heaven poured forth Israel's daily morning greeting ('Mah Tovu') and our brightest vision of flourishing Jewish life rooted beside the living waters of Torah.",
        "takeaway": "Sink your roots beside living wisdom and community warmth — then every season bears fragrance and peace.",
    },
    "/art/masei-father-child-remembering-wilderness-stations.jpg": {
        "title": "Masei — Remembering Every Station of the Journey: Rashi's Father & Child Parable",
        "verse_anchor": "Numbers 33:1–38 · The 42 Wilderness Encampments & Every Step's Purpose",
        "hotspots": [
            {"x": 36, "y": 49, "icon": "📜", "label": "Rashi's Parable: A Father Remembering Every Stop (Num 33:1)", "detail": "Rashi compares the 42 journeys to a loving king retracing the road with his healed child: 'Here we rested, here you found cool water, here I carried you' — gratitude turns every past mile into a testament of kindness."},
            {"x": 68, "y": 66, "icon": "⛺", "label": "42 Stations of Spiritual Growth (Baal Shem Tov · Num 33:20–36)", "detail": "The Baal Shem Tov teaches that every person travels through 42 life stages from birth to fulfillment — each desert oasis and encampment teaches strength needed for the next stage."},
            {"x": 83, "y": 38, "icon": "🌿", "label": "Every Faithful Step Leads Homeward (Eretz Yisrael · Num 33)", "detail": "Beyond the final golden ridge shine the terraced green hills of the Land of Israel — showing that no faithful step through the wilderness is ever wasted."},
        ],
        "visual_details": [
            "Loving bearded father resting a gentle hand on his young son's shoulder as they hold an unrolled blank ivory journey scroll together on a desert overlook.",
            "Sunlit winding desert trail linking palm-shaded oases and tidy cream-linen tent encampments through sandstone canyons.",
            "Lush terraced green hillsides of the Land of Israel glowing softly under warm morning sunlight on the horizon.",
        ],
        "torah_meaning": "Parashat Masei records every encampment by name — even the difficult ones — to teach that looking back with gratitude transforms our personal history into wisdom and confidence for tomorrow.",
        "takeaway": "Pause to remember the quiet turning points that carried you here — every chapter of your journey has prepared you for home.",
    },
    "/art/masei-levite-teaching-cities-open-gates-refuge.jpg": {
        "title": "Masei — The 48 Levite Teaching Cities, Open Greenbelts & Sanctuary of Refuge",
        "verse_anchor": "Numbers 35:1–29 · Migrash Open Greenbelts, Torah Mentors & Fair Assembly Justice",
        "hotspots": [
            {"x": 18, "y": 56, "icon": "🌿", "label": "Sacred Greenbelts Around 48 Levite Cities (Migrash · Num 35:2–5)", "detail": "Pastures, wildflower meadows, and olive groves encircle the hilltop Levite city — the Torah's original urban green-space law protecting natural beauty, clean air, and open land around every community."},
            {"x": 49, "y": 59, "icon": "🕊️", "label": "Levite Teachers Welcoming the Traveler (Arei Miklat · Makkot 10a)", "detail": "At wide-open gates approached by a smooth highway, white-clad Levite teachers greet a weary traveler with cool water — Talmud Makkot 10a teaches that a City of Refuge is a sanctuary of Torah teachers where lives are protected, healed, and rebuilt."},
            {"x": 85, "y": 68, "icon": "⚖️", "label": "Fair Deliberation Before the Assembly (Num 35:12, 24)", "detail": "Beneath a vine-draped stone portico, four community elders study calmly around a stone table — guaranteeing unhurried due process, truth, and compassionate restorative justice."},
        ],
        "visual_details": [
            "Open terraced greenbelt pastures, grazing sheep, and olive groves surrounding a sunlit limestone Judean hilltop city.",
            "Two white-clad Levite teachers offering a clay cup of cool water with open welcoming arms to a weary traveler at the wide-open stone gate.",
            "Four white-bearded community elders deliberating calmly with blank parchment scrolls under a vine-draped arched portico.",
        ],
        "torah_meaning": "Talmud Makkot 10a explains why all six Cities of Refuge were chosen from the 48 Levite cities: the finest refuge for a wounded soul is not isolation, but wise teachers, open green beauty, and fair community.",
        "takeaway": "Build open gates of welcome, calm listening, and restorative kindness wherever you live — Chazak, Chazak, VeNitchazek!",
    },
    "/art/devarim-carried-like-father-child-seir-provision.jpg": {
        "title": "Devarim — 'As a Father Carries His Child', Honest Trade Passing Seir & 'You Lacked Nothing'",
        "verse_anchor": "Deuteronomy 1:31 & 2:1–7 · Tender Guardianship, Peaceful Neighborliness & Lo Chasarta Davar",
        "hotspots": [
            {"x": 22, "y": 49, "icon": "🕊️", "label": "'As a Father Carries His Child' (Deuteronomy 1:31)", "detail": "Along the sunlit sandstone trail, a loving father carries his peacefully sleeping child while his wife smiles beside him — Moses reminds Israel that through every wilderness trial, Heaven carried them with a parent's tenderness."},
            {"x": 56, "y": 56, "icon": "⚖️", "label": "Honest Trade Passing Seir (Deuteronomy 2:4–6)", "detail": "Rather than provoking Seir, Israelite travelers respectfully pay silver coins for flatbreads, dates, and cool water — modeling peaceful neighborly respect and scrupulous honesty."},
            {"x": 86, "y": 48, "icon": "⛺", "label": "'Forty Years — You Have Lacked Nothing' (Lo Chasarta Davar · Deut 2:7)", "detail": "Across the golden valley gleams Israel's calm, thriving desert camp — reminding every generation to recognize how abundantly Heaven sustains us even in unfamiliar lands."},
        ],
        "visual_details": [
            "Bearded Jewish father carrying his sleeping young child in his arms beside his smiling wife along the sunlit rose-sandstone hills of Seir.",
            "Israelite traveler paying gleaming silver coins to a welcoming roadside oasis merchant beside baskets of flatbread, dates, and terracotta water jugs.",
            "Peaceful, orderly desert encampment resting across the golden valley beneath warm morning clouds.",
        ],
        "torah_meaning": "Before entering the Land, Moses frames Israel's forty wilderness years through gratitude: G-d carried us like a beloved child, we lacked nothing, and we march forward with honesty and respect toward our neighbors.",
        "takeaway": "Remember who carried you through hard roads, and walk through the world with fairness, gratitude, and gentle strength.",
    },
    "/art/devarim-shabbat-chazon-vision-rebuilding-love.jpg": {
        "title": "Devarim — Shabbat Chazon: Rebuilding Jerusalem Through Love, Tzedakah & Vision",
        "verse_anchor": "Deuteronomy 1–3 & Haftarah Isaiah 1:27 · Ahavat Yisrael & Vision of Peace",
        "hotspots": [
            {"x": 26, "y": 56, "icon": "🍞", "label": "Rebuilding Through Ahavat Yisrael & Tzedakah (Isaiah 1:27)", "detail": "Neighbors of every background gather under a Jerusalem pergola sharing braided Shabbat Challah, figs, and olives — fulfilling the Shabbat Chazon Haftarah: 'Zion shall be redeemed through justice, and her returnees through Tzedakah.'"},
            {"x": 52, "y": 62, "icon": "✨", "label": "Shabbat Chazon — Showing the Vision to the Next Generation", "detail": "Rabbi Levi Yitzchak of Berditchev taught that on Shabbat Chazon every soul is shown a radiant vision of the rebuilt Sanctuary — inspiring children and elders alike with joyful longing and active kindness."},
            {"x": 86, "y": 28, "icon": "🏛️", "label": "The Rebuilt Sanctuary & Universal Peace (Mount Moriah)", "detail": "Across the olive-lined Kidron valley, the peaceful white-limestone courtyards of Jerusalem and the Sanctuary glow at sunset — reminding us that every act of causeless love places another stone in its walls."},
        ],
        "visual_details": [
            "Diverse Jerusalem neighbors smiling warmly beneath a grapevine pergola as they share baskets of braided Challah, figs, and olives.",
            "White-bearded grandfather gently gesturing across the valley while a young boy and girl listen eagerly beside the limestone balustrade.",
            "Serene, intact white-stone Jerusalem and Sanctuary complex glowing in golden-rose sunset light across the olive-filled Kidron valley.",
        ],
        "torah_meaning": "Because the Second Temple fell through baseless discord, the Sages and Chassidic masters teach that Shabbat Chazon calls us to rebuild through Ahavat Chinam — warm, unhurried, unconditional love.",
        "takeaway": "Add one unexpected act of kindness and Tzedakah before Shabbat — that is how we build Jerusalem today.",
    },
    "/art/vaetchanan-nachamu-comfort-neighbor-peace.jpg": {
        "title": "Vaetchanan — Shabbat Nachamu: Comforting Jerusalem & Rejoicing in a Neighbor's Blessing",
        "verse_anchor": "Deuteronomy 5:17–6:4 & Haftarah Isaiah 40:1–9 · Nachamu Nachamu Ami & Neighborly Peace",
        "hotspots": [
            {"x": 23, "y": 55, "icon": "🤝", "label": "Rejoicing in a Neighbor's Blessing (Deut 5:17–18)", "detail": "Across a sunlit dry-stone garden wall draped with pomegranates, two smiling neighbors clasp hands in genuine warmth — fulfilling the positive heart of the Tenth Commandment: contentment and joy in a neighbor's good fortune."},
            {"x": 63, "y": 60, "icon": "🕊️", "label": "'Comfort, Comfort My People' (Shabbat Nachamu · Isaiah 40:1)", "detail": "Beneath an ancient olive tree, parents and children bring steaming tea and pomegranate blossoms to a beaming grandmother — embodying the double consolation of Shabbat Nachamu that heals sorrow into warmth."},
            {"x": 86, "y": 30, "icon": "🌅", "label": "Highway of Good Tidings to Jerusalem (Isaiah 40:3–9)", "detail": "A clear golden cobblestone road climbs peacefully toward the dawn-lit walls of Jerusalem — echoing Isaiah's joyous herald announcing peace and consolation to every home."},
        ],
        "visual_details": [
            "Two smiling neighbors clasping hands warmly across a sunlit Judean garden wall framed by ripening ruby pomegranates.",
            "Loving multi-generational family beneath an ancient olive tree bringing steaming herbal tea and pomegranate blossoms to a radiant white-haired grandmother.",
            "Clear cobblestone highway winding up across olive hillsides toward the golden dawn-lit walls of Jerusalem.",
        ],
        "torah_meaning": "Parashat Vaetchanan pairs the Ten Commandments' social harmony with Shabbat Nachamu ('Comfort, comfort My people') — teaching that true consolation begins when families and neighbors lift one another up in love.",
        "takeaway": "Bring a word of comfort to an elder and celebrate a neighbor's blessing today — that is the melody of Nachamu.",
    },
    "/art/nitzavim-lo-bashamayim-torah-close-heart.jpg": {
        "title": "Nitzavim — 'Lo BaShamayim Hi': Torah Is Very Close to You, in Your Mouth & Heart",
        "verse_anchor": "Deuteronomy 30:11–14 · Opening Verse of Tanya & Bringing Wisdom Into Loving Action",
        "hotspots": [
            {"x": 16, "y": 36, "icon": "☁️", "label": "'Not in Heaven, Nor Across the Sea' (Lo BaShamayim Hi · Deut 30:12–13)", "detail": "High clouds and the distant blue sea shine beyond the arched window — Moses assures Israel that holiness is never reserved for distant clouds or unreachable oceans."},
            {"x": 44, "y": 80, "icon": "📜", "label": "'Very Close to You — In Your Mouth & Heart' (Tanya · Deut 30:14)", "detail": "Right at the family wooden table, father, mother, and child smile over a Torah scroll with hand over heart — the Alter Rebbe opens the Tanya with this verse to teach that every single soul has the natural ability to love G-d and live Torah."},
            {"x": 80, "y": 56, "icon": "🧺", "label": "'LaAsoto' — Turning Wisdom Into Everyday Loving Deeds (Deut 30:14)", "detail": "At the sunlit doorway, an older daughter hands fresh figs and warm flatbread to an elderly neighbor — fulfilling the crowning word of the verse: 'in your mouth and in your heart, to DO it.'"},
        ],
        "visual_details": [
            "Arched limestone window opening onto sunlit clouds soaring above a tranquil distant Mediterranean horizon.",
            "Smiling bearded father with hand over heart, modest mother, and eager young child gathered over an unrolled ivory scroll beside a clay cup and brass lamp.",
            "Joyful daughter handing a woven basket of fresh figs and warm flatbread to a smiling elderly neighbor at the sunlit doorway.",
        ],
        "torah_meaning": "Deuteronomy 30:14 ('Ki Karov Eilecha HaDavar Me'od') is both the bridge between Parashat Nitzavim and Rosh Hashanah and the opening motto of Chabad's Tanya: spiritual greatness begins right at your own table and doorstep.",
        "takeaway": "Don't wait for distant perfection — bring one warm word of Torah and one concrete act of kindness to life today.",
    },
    "/art/nitzavim-ingathering-ends-of-heaven-teshuvah.jpg": {
        "title": "Nitzavim — Eternal Promise of Teshuvah & The Joyful Ingathering from the Ends of Heaven",
        "verse_anchor": "Deuteronomy 30:1–5 · VeShavta Ad Hashem & Coming Home With Joy",
        "hotspots": [
            {"x": 21, "y": 67, "icon": "🌿", "label": "Ingathering from the Ends of Heaven (Deut 30:4)", "detail": "Streams of joyful families holding tambourines and olive branches wind homeward from distant misty valleys — fulfilling G-d's promise that even from the farthest horizon of heaven, not a single soul will be left behind."},
            {"x": 65, "y": 62, "icon": "🤗", "label": "Teshuvah — Returning Home to Open Arms (Deut 30:2–3)", "detail": "A beaming grandfather in his fringed Tallit opens his arms wide as grandchildren run eagerly to greet him — capturing the true meaning of Teshuvah: not guilt, but coming home to who you truly are."},
            {"x": 65, "y": 29, "icon": "🏛️", "label": "Open Gates & Flourishing Land of Promise (Deut 30:5)", "detail": "High above terraced vineyards and olive groves, the sunlit arched gateway of Jerusalem stands wide open — fulfilling 'G-d will bring you to the land your ancestors possessed, and make you flourish.'"},
        ],
        "visual_details": [
            "Joyful multi-generational families carrying tambourines and olive branches walking homeward along a winding olive-lined hillside road.",
            "Radiant white-bearded grandfather draped in a traditional Tallit opening his arms wide as children run joyfully into his embrace.",
            "Sunlit honey-limestone walls and wide-open arched gateway of Jerusalem shining above terraced vineyards under golden-rose dawn clouds.",
        ],
        "torah_meaning": "Rambam (Laws of Teshuvah 7:5) cites Deuteronomy 30:1–5 as the Torah's ironclad guarantee that Israel will return in Teshuvah and immediately be redeemed — no exile is ever final.",
        "takeaway": "Take one sincere step toward home today — Heaven meets every returning step with open arms.",
    },
    "/art/nitzavim-selichot-elul-dawn-open-heart.jpg": {
        "title": "Nitzavim & Vayeilech — Elul Selichot Dawn, Opening the Heart & 'The King Is in the Field'",
        "verse_anchor": "Deuteronomy 30:6–10 & Elul Selichot · HaMelech BaSadeh & Generational Warmth",
        "hotspots": [
            {"x": 24, "y": 52, "icon": "🕯️", "label": "Dawn Selichot in the Month of Elul (Deut 30:5–10)", "detail": "Beneath glowing amber synagogue lanterns before sunrise, dignified early risers wrapped in woolen Tallitot gather quietly for Selichot — awakening mercy, peace, and renewal ahead of Rosh Hashanah."},
            {"x": 58, "y": 59, "icon": "🤍", "label": "Opening the Hearts of Parents & Children (Deut 30:6)", "detail": "Beside a wooden shtender and Tzedakah box, a white-bearded grandfather gently drapes a Tallit over his smiling grandson's shoulders — bringing alive 'G-d will open your heart and your children's hearts to love Him.'"},
            {"x": 86, "y": 36, "icon": "🌅", "label": "'The King Is in the Field' (HaMelech BaSadeh · Alter Rebbe)", "detail": "Rose-gold dawn warms the open olive and wheat fields outside the stone wall — evoking the Alter Rebbe's beloved Chabad parable of Elul: the King steps out into the open field to greet every soul warmly, right where they stand."},
        ],
        "visual_details": [
            "Lantern-lit limestone synagogue colonnade at pre-dawn with dignified Jewish men in striped Tallitot and modest women arriving for Selichot.",
            "Tender white-bearded grandfather draping a cream-and-blue Tallit over his smiling grandson's shoulders beside a carved wooden lectern and slotted Tzedakah box.",
            "Radiant rose-gold Elul sunrise spreading warmly across terraced olive and wheat fields beyond the courtyard wall.",
        ],
        "torah_meaning": "The Alter Rebbe's famous Elul parable teaches that during the weeks of Nitzavim and Vayeilech, Heaven meets us out in the everyday field with an open smile — making prayer, Tzedakah, and Teshuvah deeply joyful and close.",
        "takeaway": "Step into the day with a small coin of Tzedakah and an open heart — the King is already out in the field waiting to greet you.",
    },
    "/art/haazinu-aseret-yemei-teshuvah-reconciliation-mercy.jpg": {
        "title": "Ha'azinu — Aseret Yemei Teshuvah: Reconciliation, Mercy & Returning With Whole Heart",
        "verse_anchor": "Deuteronomy 32:36 & Shabbat Shuvah (Hosea 14:2) · Mishnah Yoma 8:9 Forgiveness & Renewal",
        "hotspots": [
            {"x": 31, "y": 56, "icon": "🤝", "label": "Reconciliation Between Friends (Mishnah Yoma 8:9)", "detail": "Beneath an autumn pomegranate tree, two bearded friends clasp hands with radiant smiles — the Mishnah teaches that Yom Kippur only atones for wrongs between people once we first apologize and make peace with our neighbor."},
            {"x": 81, "y": 74, "icon": "💧", "label": "Living Waters, Prayer & Sweet Renewal (Aseret Yemei Teshuvah)", "detail": "Beside a sparkling limestone spring fountain, an elder and young family gather with prayer books, crisp apples, and golden honey — washing away past mistakes and stepping into a sweet New Year."},
            {"x": 85, "y": 26, "icon": "🕊️", "label": "White Curtains of Shabbat Shuvah & Yom Kippur (Hosea 14:2)", "detail": "Across the olive valley stands a sunlit stone synagogue draped in pure white linen curtains — welcoming the whole community into Shabbat Shuvah ('Return, O Israel!') and Yom Kippur's pure mercy."},
        ],
        "visual_details": [
            "Two bearded friends clasping hands warmly in forgiveness beneath an autumn pomegranate tree heavy with ruby fruit.",
            "Elder and young family holding leather prayer books beside a carved stone spring fountain, basket of apples, and golden honey jar.",
            "Sunlit limestone synagogue perched on the hillside with billowing pure white linen curtains framed in its open doorway.",
        ],
        "torah_meaning": "Parashat Ha'azinu is read during the Ten Days of Teshuvah (Shabbat Shuvah): before standing before Heaven on Yom Kippur, Torah asks us to heal our earthly friendships with humility, honesty, and warmth.",
        "takeaway": "Reach out to forgive or ask forgiveness today — a reconciled heart opens every gate of Heaven.",
    },
    "/art/vezot-rolling-torah-deuteronomy-to-bereshit.jpg": {
        "title": "V'Zot HaBerachah — Simchat Torah: Rolling Immediately from Deuteronomy Back to Bereshit",
        "verse_anchor": "Deuteronomy 34:12 → Genesis 1:1 · Chatan Torah, Chatan Bereshit & Kol HaNe'arim",
        "hotspots": [
            {"x": 25, "y": 48, "icon": "📜", "label": "Chatan Torah Completing Deuteronomy (Deut 34:12)", "detail": "An honored white-bearded elder wrapped in his striped woolen Tallit smiles with deep gratitude as he finishes the final words of Sefer Devarim: 'In the eyes of all Israel — Chazak, Chazak, VeNitchazek!'"},
            {"x": 40, "y": 70, "icon": "🔄", "label": "Rolling Immediately Back to Bereshit (Chatan Bereshit · Eternal Circle)", "detail": "Elder and younger scholar hold the carved Etz Chaim rollers together over the sapphire velvet Bimah, rolling the scroll seamlessly back to Genesis 1:1 — teaching that Torah never ends; every completion is a joyful new beginning."},
            {"x": 79, "y": 64, "icon": "🍎", "label": "Kol HaNe'arim — Blessing All the Children Beneath One Tallit", "detail": "Beaming boys and girls gather beneath a raised silk Tallit canopy holding festive flags, ribbons, and red apples — celebrating every child inheriting the living joy of Torah."},
        ],
        "visual_details": [
            "Honored white-bearded Chatan Torah in a cream-and-blue wool Tallit smiling warmly at the velvet-draped synagogue Bimah.",
            "Chatan Torah and joyful younger Chatan Bereshit turning the carved wooden Etz Chaim rollers of the open ivory Torah scroll together.",
            "Smiling children holding plain festive flags, ribbons, and red apples beneath a grand raised Tallit canopy in front of the Ark.",
        ],
        "torah_meaning": "Why do we read Genesis 1:1 on the very same morning we finish Deuteronomy 34:12? To declare that Torah is an eternal circle of joy — we never graduate from learning, we only begin again with deeper love.",
        "takeaway": "Celebrate every milestone by opening the next chapter immediately with curiosity, gratitude, and joy — Chazak, Chazak, VeNitchazek!",
    },
    "/art/bereshit-garden-of-eden-four-rivers-stewardship.jpg": {
        "title": "Bereshit — The Garden of Eden: Living River, Fruitful Trees & Stewardship of Creation",
        "verse_anchor": "Genesis 2:8–19 · Nahar Yotzei MeEden & 'To Tend It and Guard It' (Le'Ovdah U'LeShomrah)",
        "hotspots": [
            {"x": 15, "y": 29, "icon": "🌳", "label": "Fruitful Trees of Gan Eden (Genesis 2:9)", "detail": "Ruby pomegranates, golden figs, ivory almond blossoms, and olive boughs hang heavy in morning light — fulfilling 'every tree pleasant to the sight and good for food,' a world crafted with beauty and generosity."},
            {"x": 40, "y": 67, "icon": "💧", "label": "The Living River Issuing from Eden (Gen 2:10)", "detail": "A crystalline turquoise spring cascades over mossy limestone into a winding golden-valley river — 'A river issued from Eden to water the garden,' nourishing all life with flowing blessing."},
            {"x": 77, "y": 75, "icon": "🦌", "label": "'To Tend It and Guard It' — Harmony of Creation (Gen 2:15, 19)", "detail": "Spotted gazelles drink calmly at the riverbank beneath two peaceful white doves — Midrash Kohelet Rabbah reminds us that G-d showed humanity the beauty of Creation saying: 'Take care not to spoil My world.'"},
        ],
        "visual_details": [
            "Lush ancient trees laden with ruby pomegranates, ripe figs, ivory almond blossoms, and olive boughs bathed in morning sunlight.",
            "Crystalline turquoise spring cascading over mossy limestone ledges into a sparkling winding river flowing toward golden dawn hills.",
            "Two spotted gazelles drinking peacefully at the water's edge beneath two white doves perched on a flowering myrtle branch.",
        ],
        "torah_meaning": "Genesis 2:15 defines humanity's very first vocation in the Garden of Eden: 'Le'Ovdah U'LeShomrah — to tend it and to guard it.' Caring for Creation with gratitude and restraint is a foundational mitzvah.",
        "takeaway": "Step outside today with awe and gratitude — guard the beauty of G-d's world as a faithful caretaker.",
    },
    "/art/bereshit-noah-found-grace-shabbat-blessing.jpg": {
        "title": "Bereshit — 'Noah Found Grace (Chen)': Planting Hope & Quiet Integrity",
        "verse_anchor": "Genesis 5:28–6:8 · VeNoach Matza Chen & Comforting the Earth With Patient Faith",
        "hotspots": [
            {"x": 31, "y": 74, "icon": "🌱", "label": "Noah Planting Cedars & Comforting Toil (Gen 5:29)", "detail": "Kneeling beside a simple hand-plow and shovel, Noah tenderly plants a young cedar sapling — fulfilling his father's blessing 'This one shall comfort us from our toil' and the Midrash that Noah planted cedars with patient faith."},
            {"x": 65, "y": 62, "icon": "🍞", "label": "'Noah Found Grace (Chen)' — Quiet Integrity & Hospitality (Gen 6:8)", "detail": "Beneath a grapevine pergola, Noah's wife and three sons serve warm flatbread, figs, and cool water to passing neighbors — showing how quiet kindness and integrity shine brightest in a noisy world."},
            {"x": 84, "y": 24, "icon": "🌅", "label": "Grace Shining Amid Gathering Clouds (Gen 6:8)", "detail": "Warm golden afternoon light breaks naturally beneath soft silver clouds over the terraced hills — bridging the closing verse of Parashat Bereshit straight into next week's covenant of renewal in Parashat Noach."},
        ],
        "visual_details": [
            "Humble bearded Noah kneeling beside a wooden hand-plow and shovel pressing dark soil gently around a young cedar sapling.",
            "Noah's wife and three young sons welcoming neighbors beneath a vine-shaded stone pergola with baskets of flatbread, figs, and clay pitchers.",
            "Warm golden afternoon sunlight breaking beneath soft silver clouds across peaceful terraced olive hillsides.",
        ],
        "torah_meaning": "Parashat Bereshit closes with a single glowing promise: 'And Noah found grace (Chen) in the eyes of G-d' (Gen 6:8) — proving that one faithful, hospitable household can carry hope for an entire world.",
        "takeaway": "Plant something lasting for tomorrow and welcome someone with warmth today — quiet integrity always finds grace.",
    },
    "/art/noach-seven-noahide-laws-stewardship-ararat.jpg": {
        "title": "Noach — Universal Stewardship, Compassion & The Seven Noahide Laws",
        "verse_anchor": "Genesis 9:7–17 · Sheva Mitzvot Bnei Noach & Renewing the Earth in Peace",
        "hotspots": [
            {"x": 34, "y": 72, "icon": "🕊️", "label": "Compassion for Every Living Creature & Olive Leaf (Gen 9:9–10)", "detail": "Noah tenderly offers fresh green shoots and cool water to a fawn and lambs beside a white dove holding a fresh olive sprig — honoring G-d's covenant with 'every living creature' and the Noahide command of kindness to animals."},
            {"x": 70, "y": 71, "icon": "⚖️", "label": "Seven Smooth Stones — The Seven Noahide Laws (Gen 9:7)", "detail": "Around an unhewn limestone slab, Noah's sons and daughters-in-law arrange seven river stones alongside olive saplings and seed grain — symbolizing the Seven Noahide Laws of justice, honesty, family sanctity, and revering G-d given to all humanity."},
            {"x": 77, "y": 23, "icon": "⛰️", "label": "The Ark Resting Quietly on Mount Ararat (Gen 8:4)", "detail": "High above terraced green valleys and clear mountain streams, the timber Ark rests peacefully beneath clearing morning clouds — a lasting monument that mercy and renewal always follow the storm."},
        ],
        "visual_details": [
            "Elder Noah in earth-toned robes kneeling on lush grass to feed a spotted fawn and young lambs while a pure white dove with an olive sprig rests on a mossy boulder.",
            "Shem, Ham, Japheth, and their modestly dressed wives gathered around a limestone slab with seven smooth river stones, golden grain bowls, and woven baskets of olive saplings.",
            "The weathered wooden Ark perched high on the misty ridges of Mount Ararat above freshly blooming green mountain terraces.",
        ],
        "torah_meaning": "In Genesis 9:7–17, G-d establishes an everlasting covenant with Noah, his children, and every living creature — anchoring universal human civilization in the Seven Noahide Laws of justice, compassion, and reverence for life.",
        "takeaway": "Honor the universal bond of Creation today through one quiet act of fairness, gratitude, or kindness to a living creature.",
    },
    "/art/noach-shem-ever-seventy-nations-shinar.jpg": {
        "title": "Noach — House of Study of Shem & Ever, Seventy Nations & Shinar",
        "verse_anchor": "Genesis 10:22–11:11 · True Unity Through Humility, Diverse Peoples & Enduring Wisdom",
        "hotspots": [
            {"x": 24, "y": 74, "icon": "📜", "label": "Beit Midrash of Shem & Ever (Gen 10:22, 11:10)", "detail": "Beneath a humble hilltop stone archway, elder Shem teaches attentive students around open scrolls — preserving the quiet chain of faith, learning, and human dignity from Noah straight to Abraham."},
            {"x": 62, "y": 65, "icon": "🌍", "label": "Seventy Families Spreading Across the Earth in Peace (Gen 10:32)", "detail": "Along the sunlit hillside crossroads, diverse families carrying baskets of grain and olive branches greet one another warmly as they travel to their distinct lands — celebrating peaceful human diversity over forced uniformity."},
            {"x": 85, "y": 34, "icon": "🧱", "label": "The Unfinished Brick Tower of Shinar Left Behind (Gen 11:4–8)", "detail": "Far across the golden valley beyond the river, the half-built stepped mud-brick tower stands silently abandoned — teaching our Sages' timeless lesson that monuments built for ego fade, while valuing people endures forever."},
        ],
        "visual_details": [
            "Bearded elder Shem teaching a quiet circle of students seated on woven mats around blank parchment rolls inside a sunlit hilltop stone archway.",
            "Modestly dressed families with children, woven grain baskets, and pack donkeys walking and greeting along winding stone-lined paths.",
            "An unfinished stepped clay-brick ziggurat standing quietly in the distant golden Plain of Shinar across a winding river.",
        ],
        "torah_meaning": "Genesis 10–11 contrasts the proud brick tower of Babel — where Midrash notes a fallen brick was mourned more than a fallen worker — with the humble lineage of Shem & Ever that treasured human dignity and brought Abraham into the world.",
        "takeaway": "Always prize people over monuments — build warmth, humility, and genuine connection wherever you stand today.",
    },
    "/art/lech-lecha-journey-from-haran-souls-canaan.jpg": {
        "title": "Lech-Lecha — Abraham & Sarah's Journey of Faith Into Canaan",
        "verse_anchor": "Genesis 12:1–8 · 'Go Forth... and Be a Blessing' & the Souls Drawn Close in Haran",
        "hotspots": [
            {"x": 27, "y": 62, "icon": "🚶", "label": "'Lech Lecha' — Abraham & Sarah Stepping Out in Faith (Gen 12:1–4)", "detail": "At age seventy-five, Abraham and Sarah leave behind everything familiar in Haran to walk toward the Land G-d will show them — answering the call 'VeHeyeh Berachah — and you shall be a blessing.'"},
            {"x": 66, "y": 65, "icon": "🍞", "label": "The Souls They Drew Close in Haran (Gen 12:5)", "detail": "Along the sunlit valley road, welcoming families share warm flatbread and journey alongside their flocks — illustrating Rashi's teaching that Abraham and Sarah welcomed men and women alike into kindness and faith."},
            {"x": 87, "y": 38, "icon": "⛺", "label": "Open Tent & Unhewn Stones at the Terebinth of Moreh (Gen 12:6–8)", "detail": "Beneath an ancient spreading terebinth tree on the Canaanite ridge, Abraham pitches a wide open-sided tent beside a clean stack of unhewn fieldstones — proclaiming G-d's hospitality and peace across the Land."},
        ],
        "visual_details": [
            "Bearded Abraham with a wooden walking staff and modestly dressed Sarah walking side by side along a stony hilltop path into Canaan.",
            "A peaceful winding caravan of families, elders, flocks, and laden pack donkeys sharing flatbread along the valley trail behind them.",
            "An open-sided woven nomad tent beneath a spreading terebinth tree beside a clean unhewn stone monument on the sunlit ridge.",
        ],
        "torah_meaning": "The Chassidic masters read 'Lech Lecha' ('Go for yourself') as an inward journey as much as a physical one — stepping beyond comfort into who your soul was truly meant to become, bringing others closer through warmth and blessing.",
        "takeaway": "Take one courageous step beyond routine today and let your warmth turn someone else's day into a blessing.",
    },
    "/art/lech-lecha-covenant-new-names-beer-lachai-roi.jpg": {
        "title": "Lech-Lecha — Be'er Lachai Ro'i & The Covenant of New Names",
        "verse_anchor": "Genesis 16:8–17:9 · G-d Who Sees the Weary & 'Father of Many Nations'",
        "hotspots": [
            {"x": 33, "y": 78, "icon": "💧", "label": "Be'er Lachai Ro'i — The Spring of Compassion (Gen 16:13–14)", "detail": "Beside a clear palm-shaded desert spring, Hagar refills her terracotta pitcher and looks up with renewed peace — naming the well 'Be'er Lachai Ro'i' in awe that G-d hears and sees every lonely heart."},
            {"x": 65, "y": 58, "icon": "🍇", "label": "Avraham & Sarah — 'Father of Many Nations' (Gen 17:4–5)", "detail": "Outside their open tent beneath the oaks of Hebron, Abraham and Sarah welcome passing travelers with figs, pomegranates, and warm flatbread — living out Abraham's new covenant name as a spiritual father to all humanity."},
            {"x": 86, "y": 30, "icon": "🌄", "label": "Everlasting Covenant Over the Land of Israel (Gen 17:7–8)", "detail": "Golden late-afternoon light washes across the terraced olive hills of Hebron — affirming G-d's Brit Olam (everlasting covenant) linking Abraham's children and the Land of Israel across all generations."},
        ],
        "visual_details": [
            "Modestly dressed Hagar kneeling beside a clear stone-rimmed oasis pool shaded by date palms, drawing water into a terracotta pitcher.",
            "Silver-bearded Abraham and smiling Sarah welcoming travelers beneath spreading oaks around a low table of pomegranates, figs, and flatbread.",
            "Sunlit terraced olive hills of Hebron glowing beneath soft late-afternoon clouds on the distant horizon.",
        ],
        "torah_meaning": "In Genesis 17:1–5, G-d adds the letter Hei — the breath of Divine compassion — into Avram and Sarai's names, elevating them to Avraham and Sarah: a household whose covenant embraces both Israel and blessing for all nations.",
        "takeaway": "See the quiet dignity in someone who feels overlooked today — compassion is where the covenant comes alive.",
    },
    "/art/vayera-abraham-plea-mercy-justice-hebron.jpg": {
        "title": "Vayera — Abraham's Plea for Justice & Mercy and Hospitality at the Gate",
        "verse_anchor": "Genesis 18:22–19:3 · 'Shall Not the Judge of All the Earth Do Justice?' & Hachnasat Orchim",
        "hotspots": [
            {"x": 36, "y": 50, "icon": "🙏", "label": "Abraham's Humble Plea for Mercy (Gen 18:23–32)", "detail": "Standing beside an ancient Hebron olive tree with one hand over his heart, Abraham pleads with courage and humility ('I am but dust and ashes') for the sake of fifty, forty, thirty, twenty, and even ten righteous souls."},
            {"x": 75, "y": 71, "icon": "🫓", "label": "Hospitality & Unleavened Bread at the Gate (Gen 19:1–3)", "detail": "In the stone courtyard beside the town gate below, Lot pours cool water and serves crisp unleavened flatbreads (Matzot — Rashi notes it was Passover) to weary travelers, showing Abraham's lesson of Hachnasat Orchim taking root."},
            {"x": 77, "y": 34, "icon": "🌅", "label": "Overlooking the Jordan Valley in Twilight Prayer (Gen 18:22)", "detail": "Before the wide terraced green plains stretching toward Moab, Abraham refuses to stand indifferent to the fate of strangers — modeling the Jewish obligation to pray and advocate for mercy even for distant cities."},
        ],
        "visual_details": [
            "Silver-bearded Abraham on a limestone Hebron overlook beneath a gnarled olive tree, hand on heart in compassionate prayer.",
            "Lot beside an arched stone town gateway pouring water from a terracotta pitcher and offering round flatbreads to two seated travelers.",
            "A serene golden-hour panorama of terraced green fields across the Jordan Valley rising toward warm misty hills.",
        ],
        "torah_meaning": "Genesis 18:23–32 reveals the twin pillars of Jewish spiritual greatness: speaking up boldly for justice and compassion for others while remaining deeply humble inside ('I am but dust and ashes').",
        "takeaway": "Speak a generous word in defense of someone today and look for the quiet good hiding inside every person you meet.",
    },
    "/art/vayera-beer-sheva-covenant-peace-eshel-inn.jpg": {
        "title": "Vayera — Be'er Sheva Covenant of Peace & Abraham's Eshel Inn",
        "verse_anchor": "Genesis 21:22–34 · Seven Ewe Lambs at the Well & Planting the Welcoming Eshel",
        "hotspots": [
            {"x": 26, "y": 54, "icon": "🤝", "label": "Covenant of Peace & Seven Ewe Lambs at Be'er Sheva (Gen 21:27–31)", "detail": "Beside the overflowing stone well and seven gentle ewe lambs (Sheva Kevasot), Abraham and King Abimelech clasp hands in a solemn pact of honesty and neighborly peace — giving Be'er Sheva ('Well of the Seven') its eternal name."},
            {"x": 65, "y": 60, "icon": "🌴", "label": "Abraham's Eshel — Food, Drink & Lodging for All (Gen 21:33)", "detail": "Beneath newly planted tamarisk trees and an open awning, Abraham's household welcomes desert travelers with flatbread, dates, olives, cool water, and shaded mats — fulfilling the Talmud's acronym E-Sh-L (Achilah, Shtiyah, Linah)."},
            {"x": 84, "y": 34, "icon": "🏜️", "label": "Calling in the Name of G-d Across the Negev (Gen 21:33)", "detail": "Warm afternoon light illuminates the amber Negev hills beyond the green oasis — showing how generous hospitality transforms a dry wilderness into a living proclamation of 'Hashem Kel Olam,' G-d of the entire universe."},
        ],
        "visual_details": [
            "Silver-bearded Abraham and King Abimelech clasping hands beside a circular stone well, overflowing water trough, and seven white ewe lambs.",
            "Travelers seated on woven mats beneath tamarisk trees and an open canvas awning enjoying flatbread, dates, olives, and cool water.",
            "Rolling sunlit amber hills of the Negev desert stretching beneath warm afternoon clouds.",
        ],
        "torah_meaning": "After resolving a dispute over water through transparent honesty rather than force, Abraham planted an Eshel — an open-door oasis inn — teaching that the truest way to proclaim G-d's Name is through generosity that nourishes every soul.",
        "takeaway": "Turn an ordinary table or workspace into a small Eshel today — offer someone warmth, honest speech, and genuine welcome.",
    },
    "/art/chayei-sara-eliezer-faithful-mission-hospitality-haran.jpg": {
        "title": "Chayei Sarah — Faithful Eliezer's Integrity: Mission Before Comfort",
        "verse_anchor": "Genesis 24:26–40 · 'I Will Not Eat Until I Have Spoken My Mission' & Gratitude",
        "hotspots": [
            {"x": 38, "y": 76, "icon": "🫓", "label": "'I Will Not Eat Until I Have Spoken My Mission' (Gen 24:33)", "detail": "Before touching the welcoming meal of warm flatbread, figs, and olives set before him, Eliezer places his hand over his heart and recounts Abraham's errand with transparent integrity — putting fidelity to a sacred trust ahead of personal comfort."},
            {"x": 52, "y": 44, "icon": "🏺", "label": "Rebecca's Modest Dignity & Golden Bracelets (Gen 24:22, 30)", "detail": "Standing serenely above attentive Bethuel and Laban with her terracotta pitcher and plain gold bracelets, Rebecca embodies the quiet kindness (Chesed) worthy of carrying Sarah's lamp into the next generation."},
            {"x": 86, "y": 46, "icon": "🐪", "label": "Feeding the Camels First in the Courtyard (Gen 24:32)", "detail": "Through the sunlit courtyard archway, attendants offer fresh straw and cool trough water to Eliezer's camels before the travelers dine — reflecting the Talmudic teaching (Berakhot 40a) to nourish one's animals before oneself."},
        ],
        "visual_details": [
            "Faithful bearded Eliezer seated on a woven cushion with hand on heart beside an untouched wooden table of flatbread, figs, olives, and terracotta pitcher.",
            "Modestly dressed Rebecca in an ivory headscarf holding a clay pitcher and wearing two plain gold bracelets while Bethuel and Laban listen intently.",
            "Through the wide sunlit stone courtyard archway, camels peacefully eating straw and drinking from a stone trough tended by attendants.",
        ],
        "torah_meaning": "Genesis 24:26–33 lingers over Eliezer's exact words and his refusal to eat until his mission is fulfilled — teaching our Sages (Midrash) that the faithful conversation of Abraham's servants is cherished as Torah itself because loyalty, gratitude, and honesty sanctify every ordinary errand.",
        "takeaway": "Honor a promise you made to someone before reaching for your own comfort today — faithful follow-through is a quiet form of holiness.",
    },
}


_DEFAULT_HOTSPOT_ANCHORS = [
    (25, 64, "✦"),
    (52, 30, "🔍"),
    (76, 58, "✨"),
]


def _clean_word_trim(text: str, limit: int) -> str:
    s = (text or "").strip()
    if len(s) <= limit:
        return s
    cut = s[:limit].rsplit(" ", 1)[0].rstrip(" ,;:-(")
    return cut if len(cut) >= 12 else s[:limit].rstrip(" ,;:-(")


def _hydrate_hotspots(entry: Dict[str, Any]) -> Dict[str, Any]:
    out = dict(entry)
    if out.get("hotspots"):
        return out
    details = out.get("visual_details") or []
    spots = []
    for idx, raw in enumerate(details[:3]):
        x, y, icon = _DEFAULT_HOTSPOT_ANCHORS[idx % len(_DEFAULT_HOTSPOT_ANCHORS)]
        txt = str(raw or "").strip()
        if " — " in txt:
            lbl, desc = txt.split(" — ", 1)
        elif ": " in txt:
            lbl, desc = txt.split(": ", 1)
        else:
            lbl, desc = f"Detail {idx + 1}", txt
        spots.append({
            "x": x,
            "y": y,
            "icon": icon,
            "label": _clean_word_trim(lbl, 40),
            "detail": _clean_word_trim(desc, 160),
        })
    out["hotspots"] = spots
    return out


def get_art_explanation(art_path: str) -> Dict[str, Any]:
    """Return structured museum explanation (hotspots, visual details, Torah/Chassidic meaning & takeaway) for any illustration."""
    key = (art_path or "").strip()
    if key in ART_EXPLANATIONS:
        return _hydrate_hotspots(ART_EXPLANATIONS[key])
    return _hydrate_hotspots({
        "title": "Illuminated Torah Sanctuary Plate",
        "verse_anchor": "Tanakh",
        "visual_details": [
            "Classical chiaroscuro composition — invites unhurried reflection on today's Torah portion.",
        ],
        "torah_meaning": "Classical commentators (Rashi, Ramban, Or HaChaim) and Chabad Chassidus teach that every detail of Scripture illuminates how to bring holiness into daily life.",
        "takeaway": "Pause to notice the deeper lesson woven into today's Torah reading.",
    })


def get_all_art_explanations() -> Dict[str, Dict[str, Any]]:
    """Return all 58 museum art explanations hydrated with interactive in-picture spatial hotspots."""
    return {k: _hydrate_hotspots(v) for k, v in ART_EXPLANATIONS.items()}
