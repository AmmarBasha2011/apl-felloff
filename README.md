Last updated: 2026-12-08

# مكتبة felloff للغة APL

مكتبة felloff للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `felloff`.

## التثبيت

```
عمار مكتبة تحميل felloff
```

أو من داخل مشروعك:

```apl
استورد felloff
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `felloff`، فلازم تكون متسطبة:

```
pip install felloff
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 33، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيلوف_ريدير_إلى_قاموس` | `felloff.reader.to_dict` | دالة |
| `فيلوف_ريدير_اقرأ_تدفق` | `felloff.reader.read_stream` | دالة |
| `فيلوف_ريدير_اقرأ_ملف` | `felloff.reader.read_file` | دالة |
| `فيلوف_ريدير_برينت_فيلتيريد` | `felloff.reader.print_filtered` | دالة |
| `فيلوف_ريدير_سطر_سيكتيون` | `felloff.reader.LineSection` | دالة |
| `فيلوف_ريدير_صفّي_سيكتيونس` | `felloff.reader.filter_sections` | دالة |
| `فيلوف_ريدير_فم_اند_مين` | `felloff.reader.fm_and_main` | دالة |
| `فيلوف_ريدير_لوديد_فرونت_ماتير` | `felloff.reader.LoadedFrontMatter` | دالة |
| `فيلوف_ريدير_ينبوت_سطر` | `felloff.reader.InputLine` | دالة |
| `فيلوف_فرونتماتير_YAML` | `felloff.frontmatter.YAML` | دالة |
| `فيلوف_فرونتماتير_YAML_حمّل` | `felloff.frontmatter.YAML.load` | دالة |
| `فيلوف_فرونتماتير_YAML_فرّغ` | `felloff.frontmatter.YAML.dump` | دالة |
| `فيلوف_فرونتماتير_فورمات` | `felloff.frontmatter.Format` | دالة |
| `فيلوف_فرونتماتير_فورمات_اكتب_فم` | `felloff.frontmatter.Format.write_fm` | دالة |
| `فيلوف_فرونتماتير_فورمات_حسب_افتح_ديليم` | `felloff.frontmatter.Format.by_open_delim` | دالة |
| `فيلوف_فرونتماتير_فورمات_حمّل` | `felloff.frontmatter.Format.load` | دالة |
| `فيلوف_فرونتماتير_فورمات_فرّغ` | `felloff.frontmatter.Format.dump` | دالة |
| `فيلوف_كلي_JSON_ينكودير` | `felloff.cli.JSONEncoder` | دالة |
| `فيلوف_كلي_JSON_ينكودير_افتراضي` | `felloff.cli.JSONEncoder.default` | دالة |
| `فيلوف_كلي_أضف_ينبوت_ملف_ارج` | `felloff.cli.add_input_file_arg` | دالة |
| `فيلوف_كلي_بريبار` | `felloff.cli.prepare` | دالة |
| `فيلوف_كلي_شغّل` | `felloff.cli.run` | دالة |
| `فيلوف_كلي_ضبط_اكتيون` | `felloff.cli.set_action` | دالة |
| `فيلوف_كلي_ضبط_بويلد_تشانجيليست` | `felloff.cli.set_build_changelist` | دالة |
| `فيلوف_كلي_فرونت_اكتيون` | `felloff.cli.front_action` | دالة |
| `فيلوف_كلي_مين_اكتيون` | `felloff.cli.main_action` | دالة |
| `فيلوف_كلي_وراب` | `felloff.cli.wrap` | دالة |
| `فيلوف_وريتير_ابلي_تشانجيس` | `felloff.writer.apply_changes` | دالة |
| `فيلوف_وريتير_اكتب_تدفق` | `felloff.writer.write_stream` | دالة |
| `فيلوف_وريتير_بارس_وقت` | `felloff.writer.parse_time` | دالة |
| `فيلوف_وريتير_تشانج` | `felloff.writer.Change` | دالة |
| `فيلوف_وريتير_تشانج_نوع` | `felloff.writer.ChangeType` | دالة |
| `فيلوف_وريتير_قائمة_نمط` | `felloff.writer.ListMode` | دالة |
| `فيلوف_HUMAN_NAME` | `felloff.HUMAN_NAME` | ثابت |
| `فيلوف_NAME` | `felloff.NAME` | ثابت |
