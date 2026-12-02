# المرجع الشامل في المعادلات التفاضلية: الأكواد والبيانات

هذا المستودع يرافق كتاب «المرجع الشامل في المعادلات التفاضلية» لـ د. مساوى بن يحيى المساوي (جامعة جازان).
فيه كود كل تجربة حاسوبية وكل شكل بياني في الكتاب، والبيانات التي يقرؤها، ودفتر Colab لكل ملف.

## التشغيل في المتصفح، بلا تثبيت
امسح رمز QR في الكتاب، أو افتح موقع الكتاب واختر الفصل:
**https://myalmusawa.github.io/deq/**

يفتح الرمز دفترًا في Google Colab. شغّل الخلية الأولى مرة واحدة لتنزيل الكود والبيانات، ثم الخلية الأخيرة.

## التشغيل على حاسوبك
```
pip install -r requirements.txt
python code/ch1/euler_coffee.py
```
يجد كل ملف مجلد البيانات من موضعه، فيُشغَّل من أي مجلد. والملحق د في الكتاب دليل مفصل.

## المجلدات
| المجلد | المحتوى |
|---|---|
| `code/chN/` | ملفات الفصل N: التجارب الحاسوبية، وما يحسب بيانات الأشكال |
| `code/out/chN/` | مخرجات التجارب كما طُبعت في الكتاب، لتقارن بها مخرجاتك |
| `data/chN/` | البيانات: ملفات المصادر تذكر مصدرها في أول سطورها بعد الرمز `#`، والباقي يحسبه الكود |
| `notebooks/chN/` | دفتر Colab لكل ملف في `code/` |
| `docs/` | موقع الكتاب، وفيه الروابط القصيرة التي تحملها رموز QR |

---
*Code and data for the Arabic textbook “A Comprehensive Reference on Differential Equations”.
Every experiment and figure has a Python file in `code/` and a Colab notebook in `notebooks/`;
the QR codes in the book point to `https://myalmusawa.github.io/deq/<chapter>/<file>`.*
