
import customtkinter as ctk
from tkinter import filedialog, messagebox
from pathlib import Path
from PIL import Image
import tensorflow as tf
import numpy as np
import json
import os

PROJECT = Path(r"C:\Users\Dell\Desktop\Kidney_Disease_Classification")
MODEL_PATH = PROJECT / "models" / "kidney_cnn_final.keras"
META_PATH = PROJECT / "models" / "metadata.json"

# أسماء الفئات الأصلية للنموذج، لا تغيّر ترتيبها
CLASSES = ["Cyst", "Normal", "Stone", "Tumor"]

# الأسماء العربية التي ستظهر في الواجهة
ARABIC_CLASSES = {
    "Cyst": "كيس",
    "Normal": "طبيعي",
    "Stone": "حصوة",
    "Tumor": "ورم"
}

# =============== إعداد التصميم ===============

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

BG = "#0B1422"
PANEL = "#121F30"
CARD = "#192B40"
TEAL = "#18C6B5"
BLUE = "#3988F7"
WHITE = "#F2F7FC"
MUTED = "#9AAFC2"
GREEN = "#25D6A2"
ORANGE = "#F5B94C"

# =============== تحميل النموذج مرة واحدة ===============

with open(META_PATH, "r", encoding="utf-8") as f:
    metadata = json.load(f)

model = tf.keras.models.load_model(MODEL_PATH)

# =============== النافذة الرئيسية ===============

app = ctk.CTk()
app.title("نظام الذكاء الاصطناعي لتصنيف صور الكلى")
app.geometry("1250x850")
app.minsize(1050, 750)
app.configure(fg_color=BG)

app.grid_columnconfigure(0, weight=3)
app.grid_columnconfigure(1, weight=2)
app.grid_rowconfigure(1, weight=1)

image_reference = None
history = []

# =============== الشريط العلوي ===============

header = ctk.CTkFrame(app, fg_color=PANEL, corner_radius=18)
header.grid(row=0, column=0, columnspan=2,
            sticky="ew", padx=22, pady=(20, 14))
header.grid_columnconfigure(0, weight=1)

brand = ctk.CTkFrame(header, fg_color="transparent")
brand.grid(row=0, column=0, sticky="w", padx=22, pady=15)

ctk.CTkLabel(
    brand, text="نظام تصنيف صور الكلى",
    font=("Arial", 25, "bold"), text_color=TEAL
).pack(side="left")

ctk.CTkLabel(
    brand,
    text="باستخدام الذكاء الاصطناعي والتعلم العميق",
    font=("Arial", 11, "bold"), text_color=MUTED
).pack(anchor="w", pady=(5, 0))

status_badge = ctk.CTkLabel(
    header, text="● النموذج جاهز",
    text_color=GREEN, fg_color=CARD,
    corner_radius=20, font=("Arial", 12, "bold"),
    padx=16, pady=9
)
status_badge.grid(row=0, column=1, padx=22)

# =============== مساحة عرض الصورة ===============

left_panel = ctk.CTkFrame(app, fg_color=PANEL, corner_radius=18)
left_panel.grid(row=1, column=0, sticky="nsew",
                padx=(22, 10), pady=5)
left_panel.grid_columnconfigure(0, weight=1)
left_panel.grid_rowconfigure(1, weight=1)

ctk.CTkLabel(
    left_panel, text="تحليل صورة الكلى",
    font=("Arial", 19, "bold"), text_color=WHITE
).grid(row=0, column=0, sticky="e", padx=22, pady=18)

image_area = ctk.CTkFrame(
    left_panel, fg_color="#0D1928",
    corner_radius=16, border_width=1,
    border_color="#294158"
)
image_area.grid(row=1, column=0, sticky="nsew",
                padx=18, pady=5)

image_label = ctk.CTkLabel(
    image_area,
    text="صورة الكلى\n\nاختر صورة للبدء بالتحليل",
    font=("Arial", 19, "bold"),
    text_color=MUTED
)
image_label.pack(expand=True, fill="both", padx=10, pady=10)

file_info = ctk.CTkLabel(
    left_panel, text="لم يتم اختيار صورة",
    font=("Arial", 12), text_color=MUTED,
    justify="right"
)
file_info.grid(row=2, column=0, sticky="e", padx=22, pady=12)

button_row = ctk.CTkFrame(left_panel, fg_color="transparent")
button_row.grid(row=3, column=0, sticky="ew", padx=18, pady=(5, 18))

# =============== لوحة النتائج ===============

right_panel = ctk.CTkFrame(app, fg_color=PANEL, corner_radius=18)
right_panel.grid(row=1, column=1, sticky="nsew",
                 padx=(10, 22), pady=5)
right_panel.grid_columnconfigure(0, weight=1)

ctk.CTkLabel(
    right_panel, text="نتائج التصنيف",
    font=("Arial", 19, "bold"), text_color=WHITE
).grid(row=0, column=0, sticky="e", padx=20, pady=18)

result_card = ctk.CTkFrame(
    right_panel, fg_color=CARD, corner_radius=16
)
result_card.grid(row=1, column=0, sticky="ew", padx=16, pady=5)

ctk.CTkLabel(
    result_card, text="التصنيف المتوقع",
    font=("Arial", 12, "bold"), text_color=MUTED
).pack(anchor="e", padx=18, pady=(16, 4))

result_class = ctk.CTkLabel(
    result_card, text="---",
    font=("Arial", 29, "bold"), text_color=TEAL
)
result_class.pack(anchor="e", padx=18)

result_confidence = ctk.CTkLabel(
    result_card, text="نسبة الثقة: --%",
    font=("Arial", 14, "bold"), text_color=WHITE
)
result_confidence.pack(anchor="e", padx=18, pady=(4, 16))

ctk.CTkLabel(
    right_panel, text="احتمالات التصنيفات",
    font=("Arial", 14, "bold"), text_color=WHITE
).grid(row=2, column=0, sticky="e", padx=20, pady=(20, 10))

bars = {}
values = {}

for i, name in enumerate(CLASSES):
    line = ctk.CTkFrame(right_panel, fg_color="transparent")
    line.grid(row=3+i, column=0, sticky="ew", padx=20, pady=8)
    line.grid_columnconfigure(0, weight=1)

    ctk.CTkLabel(
        line, text=ARABIC_CLASSES[name],
        font=("Arial", 13, "bold"), text_color=WHITE
    ).grid(row=0, column=0, sticky="e")

    values[name] = ctk.CTkLabel(
        line, text="--%",
        font=("Arial", 11, "bold"), text_color=TEAL
    )
    values[name].grid(row=0, column=1, sticky="w", padx=(10, 0))

    bars[name] = ctk.CTkProgressBar(
        line, height=10, corner_radius=8,
        progress_color=TEAL,
        fg_color="#30445A"
    )
    bars[name].grid(row=1, column=0, columnspan=2,
                    sticky="ew", pady=(7, 0))
    bars[name].set(0)

# =============== مؤشرات أداء النموذج ===============

metrics_panel = ctk.CTkFrame(app, fg_color=PANEL, corner_radius=18)
metrics_panel.grid(row=2, column=0, sticky="ew",
                   padx=(22, 10), pady=14)

ctk.CTkLabel(
    metrics_panel, text="مؤشرات أداء النموذج",
    font=("Arial", 14, "bold"), text_color=WHITE
).pack(anchor="e", padx=18, pady=(14, 8))

metric_row = ctk.CTkFrame(metrics_panel, fg_color="transparent")
metric_row.pack(fill="x", padx=12, pady=(0, 14))

accuracy = metadata.get("test_accuracy", 0) * 100
error_rate = (1 - metadata.get("test_accuracy", 0)) * 100
f1 = metadata.get("macro_f1_score", 0) * 100

for title, value in [
    ("دقة الاختبار", f"{accuracy:.2f}%"),
    ("نسبة الخطأ", f"{error_rate:.2f}%"),
    ("مقياس F1", f"{f1:.2f}%")
]:
    card = ctk.CTkFrame(metric_row, fg_color=CARD, corner_radius=12)
    card.pack(side="left", fill="both", expand=True, padx=5)

    ctk.CTkLabel(
        card, text=title, font=("Arial", 11, "bold"),
        text_color=MUTED
    ).pack(pady=(10, 3))

    ctk.CTkLabel(
        card, text=value, font=("Arial", 19, "bold"),
        text_color=GREEN
    ).pack(pady=(0, 10))

# =============== سجل الصور ===============

history_panel = ctk.CTkFrame(app, fg_color=PANEL, corner_radius=18)
history_panel.grid(row=2, column=1, sticky="ew",
                   padx=(10, 22), pady=14)

ctk.CTkLabel(
    history_panel, text="سجل التحليلات الأخيرة",
    font=("Arial", 14, "bold"), text_color=WHITE
).pack(anchor="e", padx=16, pady=(12, 5))

history_box = ctk.CTkTextbox(
    history_panel, height=85,
    fg_color=CARD, text_color=WHITE,
    font=("Arial", 11), corner_radius=10
)
history_box.pack(fill="x", padx=12, pady=(3, 12))
history_box.insert("end", "لم يتم تحليل أي صور حتى الآن.")
history_box.configure(state="disabled")

# =============== وظائف تحليل الصور ===============

def choose_image():
    global image_reference

    path = filedialog.askopenfilename(
        title="اختر صورة الكلى",
        filetypes=[
            ("ملفات الصور", "*.jpg *.jpeg *.png *.bmp"),
            ("جميع الملفات", "*.*")
        ]
    )

    if not path:
        return

    try:
        original = Image.open(path).convert("RGB")

        resized = original.resize((224, 224))
        array = np.asarray(resized, dtype=np.float32)
        array = np.expand_dims(array, axis=0)

        predictions = model.predict(array, verbose=0)[0]
        index = int(np.argmax(predictions))
        predicted_class = CLASSES[index]
        arabic_class = ARABIC_CLASSES[predicted_class]
        confidence = float(predictions[index]) * 100

        # معاينة الصورة
        preview = original.copy()
        preview.thumbnail((650, 480))

        image_reference = ctk.CTkImage(
            light_image=preview,
            dark_image=preview,
            size=preview.size
        )
        image_label.configure(image=image_reference, text="")

        # بيانات الصورة
        size_kb = os.path.getsize(path) / 1024
        file_info.configure(
            text=(
                f"اسم الملف: {Path(path).name}\n"
                f"أبعاد الصورة: {original.width} × {original.height} بكسل"
                f"     |     الحجم: {size_kb:.1f} كيلوبايت"
            )
        )

        # النتيجة
        result_class.configure(text=arabic_class)
        result_confidence.configure(
            text=f"نسبة الثقة: {confidence:.2f}%"
        )

        result_class.configure(
            text_color=GREEN if predicted_class == "Normal" else ORANGE
        )

        # الاحتمالات
        for name, score in zip(CLASSES, predictions):
            score = float(score)
            values[name].configure(text=f"{score*100:.2f}%")
            bars[name].set(score)

        # تحديث السجل
        history.append(
            f"{Path(path).name} | {arabic_class} | {confidence:.2f}%"
        )

        history_box.configure(state="normal")
        history_box.delete("1.0", "end")
        for item in reversed(history[-5:]):
            history_box.insert("end", item + "\n")
        history_box.configure(state="disabled")

        status_badge.configure(
            text="● اكتمل التحليل",
            text_color=GREEN
        )

    except Exception as e:
        messagebox.showerror("خطأ أثناء التحليل", str(e))


def clear_image():
    global image_reference

    image_reference = None
    image_label.configure(
        image=None,
        text="صورة الكلى\n\nاختر صورة للبدء بالتحليل"
    )
    file_info.configure(text="لم يتم اختيار صورة")
    result_class.configure(text="---", text_color=TEAL)
    result_confidence.configure(text="نسبة الثقة: --%")

    for name in CLASSES:
        values[name].configure(text="--%")
        bars[name].set(0)

    status_badge.configure(text="● النموذج جاهز", text_color=GREEN)


# =============== أزرار التحكم ===============

ctk.CTkButton(
    button_row,
    text="＋  اختيار صورة",
    command=choose_image,
    fg_color=TEAL,
    hover_color="#109E91",
    text_color="#071722",
    font=("Arial", 14, "bold"),
    height=46,
    corner_radius=12
).pack(side="left", fill="x", expand=True, padx=(0, 6))

ctk.CTkButton(
    button_row,
    text="مسح",
    command=clear_image,
    fg_color=CARD,
    hover_color="#30445A",
    text_color=WHITE,
    font=("Arial", 13, "bold"),
    height=46,
    corner_radius=12,
    width=100
).pack(side="left", padx=(6, 0))

# =============== تذييل الواجهة ===============

ctk.CTkLabel(
    app,
    text="نظام تصنيف صور الكلى | نموذج CNN مخصص | تم التدريب من الصفر"
         "     •     أداة بحثية تجريبية وليست تشخيصاً طبياً",
    font=("Arial", 10), text_color=MUTED
).grid(row=3, column=0, columnspan=2, pady=(0, 12))

app.mainloop()
