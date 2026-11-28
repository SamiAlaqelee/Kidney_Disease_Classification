# 🩺 Kidney Disease Classification Using Deep Learning

A Deep Learning project for classifying kidney medical images into four categories using a Custom Convolutional Neural Network (CNN) trained from scratch.

The project includes a desktop application with a graphical user interface (GUI) that allows users to upload kidney images and obtain AI-based classification predictions with confidence scores.

---

## 📌 Project Overview

Kidney diseases can appear in different forms and may require medical examination for proper diagnosis.

This project aims to demonstrate how Deep Learning and Computer Vision can be used to classify kidney images into four categories:

- **Cyst**
- **Normal**
- **Stone**
- **Tumor**

The model was built and trained from scratch using TensorFlow and Keras, without relying on pre-trained models or Transfer Learning.

---

## 🎯 Project Objectives

- Build a Custom CNN model for kidney image classification.
- Train the model from scratch.
- Classify images into four different categories.
- Evaluate model performance using testing metrics.
- Develop a desktop application for image prediction.
- Display prediction confidence and class probabilities.
- Provide a simple and user-friendly graphical interface.

---

## 🧠 Model Architecture

The project uses a Custom Convolutional Neural Network (CNN).

**Model Details:**

| Parameter | Value |
|---|---|
| Model Type | Custom CNN |
| Training Approach | Training from Scratch |
| Framework | TensorFlow / Keras |
| Input Image Size | 224 × 224 |
| Image Channels | RGB (3) |
| Number of Classes | 4 |
| Output | Multi-class Classification |

The model receives a kidney image, processes it through convolutional and classification layers, and produces prediction probabilities for the four classes.

---

## 📊 Model Performance

The model achieved the following results on the test dataset:

| Evaluation Metric | Result |
|---|---:|
| Test Accuracy | 97% |
| Test Loss | 0.0908 |
| Macro F1-Score | 97% |
| Test Error Rate | 3% |

These results represent the recorded evaluation on the test dataset and do not guarantee the same performance on new images.

---

## 🖥️ Application Interface

The project includes a desktop application built with CustomTkinter.

### Main Interface

![Application Interface](images/app_interface.png)

### Image Prediction

![Prediction Result](images/prediction_result.png)

### Training Results

![Training Results](images/training_results.png)

### Application Features

- Upload kidney images from the computer.
- Display the selected image.
- Predict the image category.
- Display prediction confidence.
- Show probability scores for all four classes.
- Display model performance metrics.
- Keep a history of the five most recent predictions.
- Select and analyze multiple images without restarting the application.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| TensorFlow | Deep Learning framework |
| Keras | Model development and training |
| NumPy | Numerical operations |
| Pillow (PIL) | Image processing |
| CustomTkinter | Desktop GUI development |
| Matplotlib | Data visualization |
| Scikit-learn | Model evaluation |
| Jupyter Notebook | Development and experimentation |

---

## 📁 Project Structure

```text
Kidney_Disease_Classification/
│
├── app/
│   └── kidney_classifier_app.py
│
├── data/
│   └── Dataset/
│
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   ├── 03_model_training.ipynb
│   └── 04_model_testing.ipynb
│
├── models/
│   ├── kidney_cnn_final.keras
│   └── metadata.json
│
├── images/
│   ├── app_interface.png
│   ├── prediction_result.png
│   └── training_results.png
│
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/SamiAlaqelee/Kidney_Disease_Classification.git
```

### 2. Navigate to the Project Directory

```bash
cd Kidney_Disease_Classification
```

### 3. Create a Virtual Environment

```bash
conda create -n kidney_ai python=3.10 -y
```

### 4. Activate the Environment

```bash
conda activate kidney_ai
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app/kidney_classifier_app.py
```

**Note:** Make sure the trained model and metadata files are available in the `models/` directory before running the application.

---

## 🔍 How to Use the Application

1. Launch the desktop application.
2. Click the **Choose Image** button.
3. Select a kidney image from your computer.
4. Wait for the model to analyze the image.
5. View the predicted category.
6. Check the confidence score and class probabilities.
7. Select another image to perform a new prediction.

---

## 📦 Dataset

The model was trained using a kidney image dataset containing four classes:

- Cyst
- Normal
- Stone
- Tumor

The dataset was organized into training, validation, and testing subsets during the model development process.

---

## 🚀 Future Improvements

- Improve model generalization on unseen images.
- Expand the dataset with more diverse samples.
- Experiment with advanced CNN architectures.
- Add explainable AI techniques such as Grad-CAM.
- Improve prediction visualization.
- Deploy the model as a web application.

---

## ⚠️ Medical Disclaimer

This project is developed for educational and research purposes only.

It is not a certified medical diagnostic system and must not be used as a substitute for professional medical advice, examination, or diagnosis.

---

## 👨‍💻 Author

**Sami Ismail Ali Al-Aqeeli**

AI Student | Deep Learning | Computer Vision

- GitHub: [SamiAlaqelee](https://github.com/SamiAlaqelee)

---

## ⭐ Acknowledgment

This project was developed as a practical application of Deep Learning and Computer Vision concepts, focusing on medical image classification using a Custom CNN trained from scratch.

If you find this project useful, feel free to give it a star ⭐.










---

# 🇾🇪 النسخة العربية | تصنيف أمراض الكلى باستخدام التعلم العميق

مشروع ذكاء اصطناعي يهدف إلى تصنيف صور الكلى الطبية باستخدام شبكة عصبية التفافية مخصصة (Custom CNN)، تم بناؤها وتدريبها من الصفر باستخدام TensorFlow وKeras.

يتضمن المشروع تطبيق سطح مكتب يسمح للمستخدم باختيار صورة للكلى وتحليلها وعرض التصنيف المتوقع ونسبة الثقة واحتمالات الفئات المختلفة.

## 📌 نظرة عامة على المشروع

يهدف هذا المشروع إلى توظيف تقنيات التعلم العميق والرؤية الحاسوبية في تصنيف صور الكلى إلى أربع فئات:

- **Cyst:** كيس.
- **Normal:** كلية طبيعية.
- **Stone:** حصوة.
- **Tumor:** ورم.

تم تطوير النموذج وتدريبه من الصفر دون استخدام نماذج مدربة مسبقاً أو تقنية Transfer Learning.

## 🎯 أهداف المشروع

- بناء نموذج ذكاء اصطناعي لتصنيف صور الكلى.
- تطوير شبكة عصبية التفافية مخصصة (CNN).
- تدريب النموذج من الصفر.
- تصنيف الصور إلى أربع فئات مختلفة.
- تقييم أداء النموذج باستخدام مقاييس التقييم.
- إنشاء تطبيق سطح مكتب بواجهة رسومية سهلة الاستخدام.
- عرض التصنيف المتوقع ونسبة الثقة واحتمالات الفئات.

## 🧠 بنية النموذج

يعتمد المشروع على شبكة عصبية التفافية مخصصة (Custom Convolutional Neural Network).

**مواصفات النموذج:**

| الخاصية | القيمة |
|---|---|
| نوع النموذج | Custom CNN |
| طريقة التدريب | التدريب من الصفر |
| إطار العمل | TensorFlow / Keras |
| حجم الصورة المدخلة | 224 × 224 |
| قنوات الصورة | RGB |
| عدد الفئات | 4 |
| نوع المهمة | تصنيف متعدد الفئات |

يستقبل النموذج صورة الكلى، ويعالجها عبر طبقات الشبكة العصبية، ثم ينتج احتمالات التصنيف للفئات الأربع.

## 📊 نتائج تقييم النموذج

حقق النموذج النتائج التالية على مجموعة الاختبار:

| مقياس التقييم | النتيجة |
|---|---:|
| دقة الاختبار (Test Accuracy) | 97% |
| خسارة الاختبار (Test Loss) | 0.0908 |
| مقياس Macro F1-Score | 97% |
| نسبة الخطأ المحسوبة | 3% |

تعكس هذه النتائج أداء النموذج على بيانات الاختبار، ولا تضمن تحقيق الدقة نفسها عند تحليل صور جديدة.

## 🖥️ واجهة التطبيق

يحتوي المشروع على تطبيق سطح مكتب تم تطويره باستخدام مكتبة CustomTkinter.

### الواجهة الرئيسية

![واجهة التطبيق الرئيسية](images/app_interface.png)

### نتيجة تحليل الصورة

![نتيجة تصنيف صورة الكلى](images/prediction_result.png)

### نتائج التدريب

![نتائج تدريب النموذج](images/training_results.png)

### مميزات التطبيق

- اختيار صور الكلى من جهاز الكمبيوتر.
- عرض الصورة قبل التحليل.
- تصنيف الصورة باستخدام نموذج الذكاء الاصطناعي.
- عرض الفئة المتوقعة.
- عرض نسبة الثقة في التوقع.
- عرض احتمالات الفئات الأربع.
- عرض مؤشرات أداء النموذج.
- الاحتفاظ بسجل آخر خمس صور تم تحليلها.
- تحليل صور متعددة دون الحاجة إلى إعادة تشغيل التطبيق.

## 🛠️ التقنيات والأدوات المستخدمة

| التقنية | الاستخدام |
|---|---|
| Python | لغة البرمجة الأساسية |
| TensorFlow | إطار عمل التعلم العميق |
| Keras | بناء وتدريب النموذج |
| NumPy | العمليات الحسابية والمصفوفات |
| Pillow (PIL) | معالجة الصور |
| CustomTkinter | تطوير واجهة سطح المكتب |
| Matplotlib | عرض الرسوم البيانية |
| Scikit-learn | تقييم أداء النموذج |
| Jupyter Notebook | التطوير والتجارب |

## 📁 هيكل المشروع

```text
Kidney_Disease_Classification/
│
├── app/
│   └── kidney_classifier_app.py
│
├── data/
│   └── Dataset/
│
├── notebooks/
│
├── models/
│   ├── kidney_cnn_final.keras
│   └── metadata.json
│
├── images/
│   ├── app_interface.png
│   ├── prediction_result.png
│   └── training_results.png
│
├── README.md
└── requirements.txt
```

## ⚙️ التثبيت والتشغيل

### 1. استنساخ المشروع

```bash
git clone https://github.com/SamiAlaqelee/Kidney_Disease_Classification.git
```

### 2. الدخول إلى مجلد المشروع

```bash
cd Kidney_Disease_Classification
```

### 3. إنشاء بيئة افتراضية

```bash
conda create -n kidney_ai python=3.10 -y
```

### 4. تفعيل البيئة

```bash
conda activate kidney_ai
```

### 5. تثبيت المكتبات

```bash
pip install -r requirements.txt
```

### 6. تشغيل التطبيق

```bash
python app/kidney_classifier_app.py
```

**ملاحظة:** يجب التأكد من وجود ملف النموذج المدرب وملف البيانات الوصفية داخل مجلد `models` قبل تشغيل التطبيق.

## 🔍 كيفية استخدام التطبيق

1. تشغيل التطبيق.
2. الضغط على زر اختيار صورة.
3. تحديد صورة للكلى من جهاز الكمبيوتر.
4. انتظار انتهاء عملية التحليل.
5. مشاهدة الفئة التي توقعها النموذج.
6. الاطلاع على نسبة الثقة واحتمالات التصنيفات.
7. اختيار صورة أخرى لإجراء تحليل جديد.

## 📦 مجموعة البيانات

تم استخدام مجموعة بيانات لصور الكلى تحتوي على أربع فئات:

- Cyst
- Normal
- Stone
- Tumor

تم تنظيم البيانات إلى مجموعات التدريب والتحقق والاختبار أثناء تطوير النموذج.

## 🚀 التطويرات المستقبلية

- تحسين قدرة النموذج على التعامل مع الصور الجديدة.
- زيادة تنوع وحجم مجموعة البيانات.
- تجربة بنى متقدمة للشبكات العصبية الالتفافية.
- إضافة تقنيات الذكاء الاصطناعي القابل للتفسير مثل Grad-CAM.
- تحسين عرض نتائج التصنيف.
- تطوير نسخة ويب من التطبيق.

## ⚠️ إخلاء المسؤولية الطبية

هذا المشروع مخصص للأغراض التعليمية والبحثية فقط.

لا يُعد نظاماً طبياً معتمداً للتشخيص، ولا يمكن استخدامه بديلاً عن استشارة الطبيب أو الفحص الطبي المتخصص أو التشخيص السريري.

## 👨‍💻 المطور

**سامي إسماعيل علي علي العقيلي**

طالب ذكاء اصطناعي | التعلم العميق | الرؤية الحاسوبية

- GitHub: [SamiAlaqelee](https://github.com/SamiAlaqelee)

## ⭐ كلمة أخيرة

تم تطوير هذا المشروع كتطبيق عملي لمفاهيم التعلم العميق والرؤية الحاسوبية، مع التركيز على تصنيف الصور الطبية باستخدام نموذج CNN مخصص تم تدريبه من الصفر.

إذا أعجبك المشروع، لا تنسَ دعمه بإضافة ⭐ إلى المستودع.

