# AI-use log

**Name:** Daria Kalinova
**Assignment:** Sociology homework "Religion in Europe, 2036" (individual), country: Spain
**Date:** 2026-11-26 to 2026-12-02

One continuous chat session; item 2 lists my prompts in order. The prompts are given verbatim in Ukrainian, as I wrote them.

## 1. Tool / tier / date

Claude (claude.ai chat), model Claude Opus 5.5, [your plan: Free / Pro / Max / other]. 2026-11-26, 2026-12-01 and 2026-12-02.

I uploaded my own data file (`ZA7503_v3-0-0.dta`) and the GESIS script `ZA7503_v3-0-0_missing.do` into the chat. The AI wrote and ran Python code on this file and returned tables, charts, scripts and texts.

## 2. Exact prompts used (verbatim, in order)

1. 2026-11-26: "[uploaded ZA7503_v3-0-0_missing.do and ZA7503_v3-0-0.dta] Беремо Іспанію. Порахуй для кожної хвилі і для кожного покоління (за роком народження, по 10 років), скільки відсотків людей: вірять у Бога, належать до релігії, ходять до церкви хоча б раз на місяць. Покажи таблиці і графіки. нічого свого не ви думуй все перевіряй та працюй згідно по моїм данним"

2. 2026-11-26: "Тепер зроби прогноз до 2036 року для трьох показників: віра в Бога, належність до релігії, відвідування церкви. Врахуй, що молодші покоління менш релігійні і що ті самі покоління з часом теж змінюються. Покажи діапазон (мінімум і максимум), а не одне число, і графік. Поясни простими словами, як ти рахував. Нічого не вигадуй, працюй тільки з моїми даними."

3. 2026-11-26: "Напиши сценарій на одну сторінку для звичайного читача (не науковця): якою буде релігія в Іспанії у 2036 році — хто вірить, хто належить, хто ходить до церкви — і чому. Використовуй тільки мої результати і прогноз. Чесно напиши, що прогноз для церкви найменш надійний. Простою мовою, без формул."

4. 2026-12-01: "Зроби self-test (back-cast): використай ту саму систему прогнозу, але тільки на даних до 2008 року, і «передбач» хвилю 2017 для трьох показників. Покажи таблицю «прогноз (діапазон) vs реальність 2017» і графік. Напиши, чи потрапила реальність у діапазон, і поясни, де метод помилився і чому. Тільки мої дані."

5. 2026-12-01: "Які слабкі місця і припущення є в моєму прогнозі до 2036? Що могло б зробити його неправильним? Перелічи коротко, без вигадок, тільки те, що випливає з моїх даних і методу."

6. 2026-12-02: "Зроби ще один back-cast: за даними до 1999 року передбач хвилі 2008 і 2017. Порівняй з реальністю в одній таблиці."

7. 2026-12-02: "Підготуй усе для GitHub. Напиши файл README.md: про що робота, яка країна, звідки дані (GESIS, ZA7503 v3.0.0, doi:10.4232/1.14021), у якому порядку запускати скрипти, і список усіх файлів з поясненням. Напиши, що файл .dta не викладено, бо дані не можна поширювати, і як його завантажити. Дай список файлів, які треба покласти в репозиторій."

8. 2026-12-02: "Склади чернетку AI_log.md з чотирма частинами: інструмент, тариф і дати; усі мої промпти з цього чату дослівно; що я зробила з кожною відповіддю; одне твердження, перевірене за джерелом. Для перевірки візьми твердження «EVS Trend File містить 5 хвиль і понад 224 000 респондентів» і джерело — сторінку GESIS ZA7503. Нічого не вигадуй."

9. 2026-12-02: "Сценарій: заміни підпис «@daria» на «Дар'я Калінова»; у першому реченні прибери слово «вперше»; виправ «Віру в Бога та саме метод» на «Віру в Бога той самий метод»; у розділ «Що варто пам'ятати» додай речення: «Коли я перевіряла метод на минулих даних, реальна віра і належність щоразу опинялися біля нижньої межі прогнозу або нижче, тож у 2036 році цифри, найімовірніше, будуть ближчими до нижніх меж». Збережи як SCENARIO.md."

10. 2026-12-02: "[uploaded AI-Use-Log_14.09_1.pdf] Підготуйте всі файли для GitHub. Усі переклади англійською: SCENARIO.md, README.md, AI_log.md, підписи на графіках і в Excel. Мої підказки в AI_log.md залишилися дослівно українською, як я їх писала. Цифри не змінюй і нічого не вигадуй. Після перекладу перезапустіть скрипти й перевірте, що всі цифри ті самі.
    Дайте один архів із такими файлами:
    * spain_religiosity.py, forecast.py, fchart.py, backcast.py, backcast_chart.py, backcast1999.py
    * вимоги.txt, .gitignore
    * Іспанія_релігійність_EVS.xlsx
    * прогноз_2036.csv, зворотний переказ_2017.csv, зворотний переказ_1999_до_2008_2017.csv
    * fig1_spain_by_wave.png, fig2_spain_by_cohort.png, fig3_spain_cohort_by_wave.png, fig4_spain_forecast_2036.png, fig5_backcast_2017.png
    * README.md, SCENARIO.md (авторка Daria Kalinova, з графіком fig4 після першого абзацу), AI_log.md
    Без .dta, без .pkl і без MY_FORECAST.md."

## 3. What I did with the output

This was iterative work, not a single accept or reject:

- **Limited the AI to my data.** In almost every prompt I required it to work only with my data and not to make anything up. All figures come from my EVS file, and the AI showed which variables it used (F050, F024, F028, weight S017).
- **Did not take the first forecast as final.** After the 2036 forecast (prompt 2), I asked the AI to test the method on the past (prompt 4), to list its weak points and assumptions (prompt 5), and to run a second, longer back-cast from 1999 (prompt 6).
- **Changed my interpretation because of the self-tests.** Both back-casts showed that actual belief and belonging ended up near the lower bound of the forecast or below it. I added my own sentence about this to the scenario (prompt 9).
- **Accepted a bug fix that the AI disclosed itself.** While running the second back-cast, the AI found that in one scenario a single cohort could get a negative percentage. It fixed `forecast.py` and re-ran everything. I accepted the fix: for church attendance in 2036, the main range became 8–21% instead of 7–21%, and the wider range 5–28% instead of 4–28%. The numbers in the scenario were updated. I did not rely on this fix blindly: a percentage below 0% is impossible, so the fix makes sense, and I had the corrected scripts re-run independently in my other chat — all tables matched. I also noted that the fix changed only the lower bounds for church attendance, not the conclusions.
- **Edited the scenario.** I changed the wording of the AI's draft: replaced the byline with my name, removed one word from the first sentence, fixed a grammar error and added my own sentence (prompt 9).
- **Required a check after translation.** I asked for the deliverables in English and for the scripts to be re-run (prompt 10). After the re-run, all numbers in the tables and in Excel were identical to the earlier version.
- **Checked the results myself.** I checked all the results myself.

## 4. One claim I checked

**Claim:** the EVS Trend File contains 5 waves and more than 224,000 respondents.

**Sources checked against:**
- GESIS record for ZA7503: https://data.gesis.org/gesiskg/resource/ZA7503 — states that the file is built from the five EVS waves and that more than 224,000 respondents were interviewed.
- GESIS page "EVS Trend File 1981–2017": https://www.gesis.org/en/european-values-study/data-and-documentation/evs-trend-file-1981-2017 — gives 224,434 respondents: 19,378 (1981), 38,213 (1990), 41,125 (1999), 66,280 (2008), 59,438 (2017).
- My own data file `ZA7503_v3-0-0.dta` (counted with code): 224,434 rows and 5 values of the wave variable S002EVS; the number of respondents in each wave matches the GESIS figures exactly.

**Result:** Confirmed.

**Note:** GESIS gives the number of countries differently: 48 countries/regions on the ZA7503 record, 49 in other GESIS materials. My file has 49 different country codes (S003). This does not affect the claim, which is about waves and respondents.

On 26.11.2026 I opened https://search.gesis.org/research_data/ZA7503 myself: the abstract says the file is built from the five EVS waves, 160 surveys, more than 224,000 respondents from 48 countries/regions. This confirms the claim.
