# Typeface selection and delivery

After the user confirms their choices, record the typeface families for Chinese, English, and Arabic numerals separately. They may change one independently, for example selecting Microsoft YaHei for Chinese and retaining Nexa for English and numerals. A spelled-out Chinese number such as “三位” (“three people”) uses the Chinese typeface. In “12 人” (“12 people”) and “AI 示意” (“AI illustration”), style each run according to its script.

| Text | Default typeface | Implementation |
|---|---|---|
| Simplified Chinese and Chinese punctuation | Noto Sans SC | The package includes Regular and Bold under the [font license](../assets/fonts/noto-sans-sc/OFL.txt). Look up the precise family and weight. Applications may list Source Han Sans CN, 思源黑体 (the Chinese family name for Source Han Sans), Noto Sans CJK SC, and Noto Sans SC under distinct names. |
| English, Arabic numerals, and Western punctuation | Nexa | Use fonts licensed for the device. Some local versions register weights separately under names such as Nexa Regular and Nexa Bold. Set body copy, numerals, and emphasis using the actual registered names. Obtain the font and applicable license from [Fontfabric](https://www.fontfabric.com/fonts/nexa/). |

If a selected font is missing on the target machine, identify the exact family and ask the user to supply a licensed copy or select a substitute. Produce the deck after they confirm. When the user chooses Microsoft YaHei or another family, also check its availability on the destination device and in the export environment. Follow the applicable redistribution license when supplying font files across devices. See [Fontfabric licensing](https://www.fontfabric.com/fontfabric-licensing/).

In PowerPoint, set the East Asian and Western typefaces separately on masters, body text, charts, labels, and footers. Mixed-script runs and table fields can inherit the wrong face. Split them into appropriately styled runs where needed. Treat lettering that genuinely belongs to a photographed environment as part of the image. Set report findings, sample sizes, and captions as separate text objects.

Check a two-line Chinese heading, a mixed Chinese–English text span, an aligned set of numbers, and a small footnote in the export. Applications and font versions can calculate automatic line height from different ascenders, descenders, and line gaps. After changing a typeface, inspect wrapping, baselines, leading, and top and bottom spacing. Export an actual slide at its target type sizes and inspect the font names used to catch silent substitution.
