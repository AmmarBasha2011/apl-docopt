# مكتبة docopt للغة APL

واجهات سطر الأوامر. كلمات عربية للغة APL تلف حزمة Python الحقيقية `docopt`.

## التثبيت

```
عمار مكتبة تحميل docopt
```

أو من داخل مشروعك:

```apl
استورد docopt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `docopt`، فلازم تكون متسطبة:

```
pip install docopt
```

## الكلمات اللي بتضيفها

**44 عنصراً عربياً** (الدوال: 44، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `دوك_اوبت_أي_خيارات` | `docopt.AnyOptions` | دالة |
| `دوك_اوبت_ارجومينت` | `docopt.Argument` | دالة |
| `دوك_اوبت_ارجومينت_بارس` | `docopt.Argument.parse` | دالة |
| `دوك_اوبت_ارجومينت_سينجل_طابق` | `docopt.Argument.single_match` | دالة |
| `دوك_اوبت_باتيرن` | `docopt.Pattern` | دالة |
| `دوك_اوبت_باتيرن_فيكس` | `docopt.Pattern.fix` | دالة |
| `دوك_اوبت_باتيرن_فيكس_ريبيتينج_ارجومينتس` | `docopt.Pattern.fix_repeating_arguments` | دالة |
| `دوك_اوبت_باتيرن_فيكس_يدينتيتيس` | `docopt.Pattern.fix_identities` | دالة |
| `دوك_اوبت_بارس_اتوم` | `docopt.parse_atom` | دالة |
| `دوك_اوبت_بارس_ارجف` | `docopt.parse_argv` | دالة |
| `دوك_اوبت_بارس_باتيرن` | `docopt.parse_pattern` | دالة |
| `دوك_اوبت_بارس_تسلسل` | `docopt.parse_seq` | دالة |
| `دوك_اوبت_بارس_ديفاولتس` | `docopt.parse_defaults` | دالة |
| `دوك_اوبت_بارس_شورتس` | `docopt.parse_shorts` | دالة |
| `دوك_اوبت_بارس_لونج` | `docopt.parse_long` | دالة |
| `دوك_اوبت_بارس_يكسبر` | `docopt.parse_expr` | دالة |
| `دوك_اوبت_بارينت_باتيرن` | `docopt.ParentPattern` | دالة |
| `دوك_اوبت_بارينت_باتيرن_فلات` | `docopt.ParentPattern.flat` | دالة |
| `دوك_اوبت_برينتابل_وساج` | `docopt.printable_usage` | دالة |
| `دوك_اوبت_تشيلد_باتيرن` | `docopt.ChildPattern` | دالة |
| `دوك_اوبت_تشيلد_باتيرن_طابق` | `docopt.ChildPattern.match` | دالة |
| `دوك_اوبت_تشيلد_باتيرن_فلات` | `docopt.ChildPattern.flat` | دالة |
| `دوك_اوبت_توكين_تدفق` | `docopt.TokenStream` | دالة |
| `دوك_اوبت_توكين_تدفق_كورينت` | `docopt.TokenStream.current` | دالة |
| `دوك_اوبت_توكين_تدفق_موف` | `docopt.TokenStream.move` | دالة |
| `دوك_اوبت_خيار` | `docopt.Option` | دالة |
| `دوك_اوبت_خيار_بارس` | `docopt.Option.parse` | دالة |
| `دوك_اوبت_خيار_سينجل_طابق` | `docopt.Option.single_match` | دالة |
| `دوك_اوبت_دوكوبت` | `docopt.docopt` | دالة |
| `دوك_اوبت_دوكوبت_لانجواج_خطأ` | `docopt.DocoptLanguageError` | دالة |
| `دوك_اوبت_دوكوبت_يكسيت` | `docopt.DocoptExit` | دالة |
| `دوك_اوبت_ريكويريد` | `docopt.Required` | دالة |
| `دوك_اوبت_ريكويريد_طابق` | `docopt.Required.match` | دالة |
| `دوك_اوبت_فورمال_وساج` | `docopt.formal_usage` | دالة |
| `دوك_اوبت_قاموس` | `docopt.Dict` | دالة |
| `دوك_اوبت_كوماند` | `docopt.Command` | دالة |
| `دوك_اوبت_كوماند_سينجل_طابق` | `docopt.Command.single_match` | دالة |
| `دوك_اوبت_واحد_ور_مور` | `docopt.OneOrMore` | دالة |
| `دوك_اوبت_واحد_ور_مور_طابق` | `docopt.OneOrMore.match` | دالة |
| `دوك_اوبت_وبتيونال` | `docopt.Optional` | دالة |
| `دوك_اوبت_وبتيونال_طابق` | `docopt.Optional.match` | دالة |
| `دوك_اوبت_يثير` | `docopt.Either` | دالة |
| `دوك_اوبت_يثير_طابق` | `docopt.Either.match` | دالة |
| `دوك_اوبت_يكستراس` | `docopt.extras` | دالة |
