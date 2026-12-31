<div dir="rtl">

# داده‌های درس

داده‌هایی که در جزوه‌ها و دفترچه‌های کارگاه به کار می‌روند و از کتابخانه‌های پایتون (مانند `seaborn` و `scikit-learn`) نمی‌آیند، در این پوشه‌اند تا کدها بدون وابستگی به سایت‌های دیگر اجرا شوند. کدها داده را با مسیر نسبی `../data/...` می‌خوانند؛ پس جزوه یا دفترچه را از داخل پوشه جلسه خودش (مثلاً `Part 6_Clustering`) اجرا کنید.

| فایل | داده | جلسه‌ها | منبع اصلی |
|:-:|:-:|:-:|:-:|
| `housing.csv` | مسکن کالیفرنیا (سرشماری ۱۹۹۰، ۲۰٬۶۴۰ بلوک) | ۱۷، کارگاه ۱۹ | [ageron/handson-ml2](https://github.com/ageron/handson-ml2/tree/master/datasets/housing)، برگرفته از StatLib |
| `sms.tsv` | پیامک‌های هرزنامه (۵٬۵۷۲ پیامک) | کارگاه ۲۱ | [justmarkham/DAT8](https://github.com/justmarkham/DAT8)، برگرفته از SMS Spam Collection در UCI |
| `Telco-Customer-Churn.csv` | ریزش مشتری مخابرات (۷٬۰۴۳ مشتری) | ۲۵ و کارگاه ۲۵ | [IBM/telco-customer-churn-on-icp4d](https://github.com/IBM/telco-customer-churn-on-icp4d) |
| `Mall_Customers.csv` | مشتریان مرکز خرید (۲۰۰ مشتری) | ۲۶ تا ۲۹ و کارگاه‌های آن‌ها | [tirthajyoti/Machine-Learning-with-Python](https://github.com/tirthajyoti/Machine-Learning-with-Python)، منتشرشده در Kaggle |
| `mpg.csv` | مشخصات ۳۹۸ خودرو (۱۹۷۰ تا ۱۹۸۲) | کتاب، فصل‌های ۱۲ و ۱۴ | [mwaskom/seaborn-data](https://github.com/mwaskom/seaborn-data)، برگرفته از Auto MPG در UCI |
| `online-retail-dataset.csv.gz` | تراکنش‌های یک فروشگاه اینترنتی (۵۴۱٬۹۰۹ سطر، فشرده) | ۲۹ و کارگاه‌های ۲۹ و ۳۰ | [databricks/Spark-The-Definitive-Guide](https://github.com/databricks/Spark-The-Definitive-Guide)، برگرفته از Online Retail در UCI |

فایل فروشگاه اینترنتی برای کم کردن حجم مخزن با gzip فشرده شده است (۴۵ مگابایت ← ۷ مگابایت)؛ `pd.read_csv` آن را مستقیم و بدون تغییر در نتیجه‌ها می‌خواند.

## دریافت داده‌ها

این فایل‌ها را می‌توان مستقیم و بدون دانلود در پایتون خواند:

```python
import pandas as pd

BASE = "https://raw.githubusercontent.com/haghbinh/DM_Course/main/data/"
housing = pd.read_csv(BASE + "housing.csv")
```

برای استفاده محلی، فایل را از همین صفحه دانلود کنید و آن را در پوشه‌ای به نام `data` کنار کد خود بگذارید.

## منبع و مجوز

| فایل | پدیدآورنده یا منبع | مجوز |
|:-:|:-:|:-:|
| `housing.csv` | Pace و Barry (۱۹۹۷)، نسخه تغییریافته در handson-ml2 | مخزن منبع: [Apache 2.0](licenses/Apache-2.0-handson-ml2.txt) |
| `sms.tsv` | Almeida و Hidalgo، [SMS Spam Collection](https://doi.org/10.24432/C5CC84)، UCI | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `Telco-Customer-Churn.csv` | شرکت IBM | مخزن منبع: [Apache 2.0](licenses/Apache-2.0-IBM.txt) |
| `mpg.csv` | Quinlan (۱۹۹۳)، [Auto MPG](https://doi.org/10.24432/C5859H)، UCI | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `online-retail-dataset.csv.gz` | Chen (۲۰۱۵)، [Online Retail](https://doi.org/10.24432/C5BW33)، UCI | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| `Mall_Customers.csv` | منتشرشده در [Kaggle](https://www.kaggle.com/datasets/vjchoudhary7/customer-segmentation-tutorial-in-python) | مجوز روشنی پیدا نشد |

فایل‌های `mpg.csv` و `online-retail-dataset.csv.gz` همان داده‌های UCI در قالب CSV هستند و دومی فشرده نیز شده است. مجوز داده `Mall_Customers.csv` مشخص نیست؛ این فایل تنها برای آموزش در این پوشه قرار دارد و پیش از استفاده دیگر باید شرایط آن در منبع بررسی شود.

</div>
