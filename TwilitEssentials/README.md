# Twilit Essentials — українська мова інтерфейсу

Українська локалізація інтерфейсу мода [Twilit Essentials](https://twilitrealm.dev/mods/com.dusklight.twilit_essentials/) (Fimmel) для Dusklight.

## Встановлення

1. Скопіюйте `ua.zeldatp.twilit_essentials_uk.dusk` у `data/mods` поруч із `com.dusklight.twilit_essentials.dusk`.
2. У Twilit Essentials оберіть мову «Українська».

Мод українського перекладу гри (`Twilight Princess (UA).dusk`) уже містить цю мову. Якщо він стоїть, цей мод не потрібен: ставте лише один із двох.

Шрифт Hylia в Twilit Essentials має лише латиницю (U+0020–U+00FF). Тому підписи, які Twilit Essentials малює цим шрифтом (розширений інтерфейс, колекція, мапа, швидкий доступ, спліти), лишаються англійською, доки мод не дозволить мові додати свій шрифт.

## Файли

- `mod/res/localization/uk/<feature>/<feature>.json` — переклад: 19 розділів, 2733 ключі Twilit Essentials 3.2.9 (усі ключі з README te-service-examples).
- `mod/` — вихідний код мода: реєструє мову `uk` через сервіс `com.dusklight.twilit_essentials.localization` (fallback `en`).
- `font/remap_font.py` — додає кириличні гліфи шрифту [HyliaSerifCyrillic](https://shedevr.org.ru/zelda64rus/media-fonts.html) у слоти Latin-1, які використовує кодування нашого перекладу гри.

---

# Twilit Essentials — Ukrainian UI

Ukrainian localization of the Twilit Essentials UI. Files for the authors: `mod/res/localization/uk/` (same layout as `res/localization/en/`, 2733 keys of TE 3.2.9, placeholders checked). Copy the `uk` folder next to `en` to ship it built in, or use the `.dusk` add-on that registers the language through the localization service.

Note: the `.dusk` add-on is built for our Ukrainian game patch. `mod/encode_for_game_font.py` rewrites the keys that
Twilit Essentials shows through the game message font (dialogue, letters, tutorials) into the game's Latin-1 encoding
of Cyrillic, and leaves out the keys drawn with the Hylia glyph atlas (U+0020–U+00FF only), so they fall back to
English. The JSON files in `mod/res/localization/uk/` stay plain Unicode and complete.
