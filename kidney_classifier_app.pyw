
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path
from PIL import Image, ImageTk
import numpy as np
import tensorflow as tf
import json
import os

PROJECT_DIR = Path(r"C:\Users\Dell\Desktop\Kidney_Disease_Classification")
MODEL_PATH = PROJECT_DIR / "models" / "kidney_cnn_final.keras"
METADATA_PATH = PROJECT_DIR / "models" / "metadata.json"

CLASSES = ["Cyst", "Normal", "Stone", "Tumor"]

# تحميل النموذج مرة واحدة فقط
model = tf.keras.models.load_model(MODEL_PATH)

with open(METADATA_PATH, "r", encoding="utf-8") as f:
    metadata = json.load(f)

# ألوان الواجهة
BG = "#101827"
PANEL = "#1b293b"
CARD = "#24364b"
WHITE = "#f1f5f9"
MUTED = "#a9b8ca"
BLUE = "#3b82f6"
GREEN = "#22c55e"
ORANGE = "#f59e0b"

root = tk.Tk()
root.title("Kidney AI | نظام تصنيف أمراض الكلى")
root.geometry("1100x790")
root.minsize(900, 700)
root.configure(bg=BG)

image_reference = None
selected_image_path = None

# ---------------- Header ----------------

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=28, pady=(20, 12))

tk.Label(
    header,
    text="KIDNEY AI",
    font=("Arial", 25, "bold"),
    fg=BLUE,
    bg=BG
).pack(anchor="w")

tk.Label(
    header,
    text="نظام ذكي لتصنيف صور الكلى باستخدام Deep Learning",
    font=("Arial", 12),
    fg=MUTED,
    bg=BG
).pack(anchor="w", pady=5)

# ---------------- Main layout ----------------

main = tk.Frame(root, bg=BG)
main.pack(fill="both", expand=True, padx=25, pady=10)

left = tk.Frame(main, bg=PANEL, padx=18, pady=18)
left.pack(side="left", fill="both", expand=True, padx=(0, 10))

right = tk.Frame(main, bg=PANEL, padx=18, pady=18, width=430)
right.pack(side="right", fill="both", expand=True, padx=(10, 0))
right.pack_propagate(False)

# ---------------- Image section ----------------

tk.Label(
    left,
    text="صورة الفحص",
    font=("Arial", 16, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", pady=(0, 12))

image_box = tk.Frame(left, bg=CARD, height=330)
image_box.pack(fill="both", expand=True)
image_box.pack_propagate(False)

image_label = tk.Label(
    image_box,
    text="اختر صورة كلى لبدء التحليل\n\nJPG  |  JPEG  |  PNG",
    font=("Arial", 14),
    fg=MUTED,
    bg=CARD,
    justify="center"
)
image_label.pack(fill="both", expand=True)

file_info = tk.Label(
    left,
    text="لم يتم اختيار صورة",
    font=("Arial", 10),
    fg=MUTED,
    bg=PANEL,
    justify="left"
)
file_info.pack(anchor="w", pady=12)

def choose_image():
    global image_reference, selected_image_path

    path = filedialog.askopenfilename(
        title="اختر صورة الكلى",
        filetypes=[
            ("Image files", "*.jpg *.jpeg *.png *.bmp"),
            ("All files", "*.*")
        ]
    )

    if not path:
        return

    try:
        original = Image.open(path).convert("RGB")

        # تجهيز الصورة حسب مدخلات النموذج
        resized = original.resize((224, 224))
        array = np.asarray(resized, dtype=np.float32)
        array = np.expand_dims(array, axis=0)

        # التنبؤ دون إعادة تحميل النموذج
        predictions = model.predict(array, verbose=0)[0]

        index = int(np.argmax(predictions))
        predicted_class = CLASSES[index]
        confidence = float(predictions[index]) * 100

        # عرض الصورة
        preview = original.copy()
        preview.thumbnail((460, 320))
        image_reference = ImageTk.PhotoImage(preview)

        image_label.configure(
            image=image_reference,
            text=""
        )

        selected_image_path = path

        file_size = os.path.getsize(path) / 1024
        image_format = original.format or Path(path).suffix.upper()

        file_info.configure(
            text=(
                f"اسم الملف: {Path(path).name}\n"
                f"الأبعاد الأصلية: {original.width} × {original.height}\n"
                f"الصيغة: {image_format}     |     الحجم: {file_size:.2f} KB"
            )
        )

        # النتيجة الرئيسية
        result_class.configure(text=predicted_class)
        result_confidence.configure(text=f"{confidence:.2f}%")

        if predicted_class == "Normal":
            result_card.configure(bg="#174b3a")
            result_class.configure(bg="#174b3a", fg="#86efac")
        else:
            result_card.configure(bg="#49331b")
            result_class.configure(bg="#49331b", fg="#fcd34d")

        result_card.pack(fill="x", pady=(8, 15))

        # تحديث نتائج الفئات
        for name in CLASSES:
            score = float(predictions[CLASSES.index(name)]) * 100
            value_labels[name].configure(text=f"{score:.2f}%")

            canvas = bars[name]
            canvas.delete("all")

            width = 300
            canvas.create_rectangle(
                0, 0, width, 12,
                fill="#34465c",
                outline=""
            )
            canvas.create_rectangle(
                0, 0, width * score / 100, 12,
                fill=BLUE if name != predicted_class else GREEN,
                outline=""
            )

        status.configure(
            text="تم تحليل الصورة بنجاح",
            fg=GREEN
        )

    except Exception as e:
        messagebox.showerror(
            "خطأ في تحليل الصورة",
            str(e)
        )

# ---------------- Right section ----------------

tk.Label(
    right,
    text="نتيجة التحليل",
    font=("Arial", 17, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", pady=(0, 12))

result_card = tk.Frame(right, bg=CARD, padx=15, pady=15)

tk.Label(
    result_card,
    text="التصنيف المتوقع",
    font=("Arial", 11),
    fg=MUTED,
    bg=CARD
).pack(anchor="w")

result_class = tk.Label(
    result_card,
    text="---",
    font=("Arial", 25, "bold"),
    fg=WHITE,
    bg=CARD
)
result_class.pack(anchor="w", pady=6)

result_confidence = tk.Label(
    result_card,
    text="--%",
    font=("Arial", 15, "bold"),
    fg=WHITE,
    bg=CARD
)
result_confidence.pack(anchor="w")

result_card.pack(fill="x", pady=(8, 15))

tk.Label(
    right,
    text="احتمالات الفئات",
    font=("Arial", 14, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", pady=(8, 12))

bars = {}
value_labels = {}

for name in CLASSES:
    row = tk.Frame(right, bg=PANEL)
    row.pack(fill="x", pady=7)

    tk.Label(
        row,
        text=name,
        width=12,
        anchor="w",
        font=("Arial", 11, "bold"),
        fg=WHITE,
        bg=PANEL
    ).pack(side="left")

    value_labels[name] = tk.Label(
        row,
        text="--%",
        width=8,
        font=("Arial", 10, "bold"),
        fg=WHITE,
        bg=PANEL
    )
    value_labels[name].pack(side="right")

    bars[name] = tk.Canvas(
        right,
        height=12,
        bg=PANEL,
        highlightthickness=0
    )
    bars[name].pack(fill="x", pady=(0, 5))

# ---------------- Model performance ----------------

tk.Label(
    right,
    text="أداء النموذج على بيانات الاختبار",
    font=("Arial", 13, "bold"),
    fg=WHITE,
    bg=PANEL
).pack(anchor="w", pady=(20, 10))

accuracy = metadata["test_accuracy"] * 100
error_rate = (1 - metadata["test_accuracy"]) * 100
f1 = metadata["macro_f1_score"] * 100

metrics = tk.Frame(right, bg=CARD, padx=12, pady=12)
metrics.pack(fill="x")

for label, value in [
    ("Test Accuracy", f"{accuracy:.2f}%"),
    ("Test Error Rate", f"{error_rate:.2f}%"),
    ("Macro F1 Score", f"{f1:.2f}%")
]:
    line = tk.Frame(metrics, bg=CARD)
    line.pack(fill="x", pady=4)

    tk.Label(
        line,
        text=label,
        font=("Arial", 10),
        fg=MUTED,
        bg=CARD
    ).pack(side="left")

    tk.Label(
        line,
        text=value,
        font=("Arial", 10, "bold"),
        fg=GREEN,
        bg=CARD
    ).pack(side="right")

# ---------------- Buttons ----------------

buttons = tk.Frame(root, bg=BG)
buttons.pack(fill="x", padx=25, pady=15)

tk.Button(
    buttons,
    text="＋  اختيار صورة / صورة أخرى",
    command=choose_image,
    font=("Arial", 13, "bold"),
    bg=BLUE,
    fg="white",
    activebackground="#2563eb",
    activeforeground="white",
    relief="flat",
    padx=25,
    pady=12,
    cursor="hand2"
).pack(side="left")

def clear_result():
    global image_reference, selected_image_path

    image_reference = None
    selected_image_path = None

    image_label.configure(
        image="",
        text="اختر صورة كلى لبدء التحليل\n\nJPG  |  JPEG  |  PNG"
    )

    file_info.configure(text="لم يتم اختيار صورة")
    result_class.configure(text="---", fg=WHITE, bg=CARD)
    result_confidence.configure(text="--%", bg=CARD)
    result_card.configure(bg=CARD)

    for name in CLASSES:
        value_labels[name].configure(text="--%")
        bars[name].delete("all")

    status.configure(text="جاهز لاختيار صورة جديدة", fg=MUTED)

tk.Button(
    buttons,
    text="مسح النتيجة",
    command=clear_result,
    font=("Arial", 11),
    bg=CARD,
    fg=WHITE,
    relief="flat",
    padx=20,
    pady=12,
    cursor="hand2"
).pack(side="left", padx=10)

status = tk.Label(
    buttons,
    text="جاهز لاختيار صورة",
    font=("Arial", 10),
    fg=MUTED,
    bg=BG
)
status.pack(side="right")

tk.Label(
    root,
    text="تنبيه: ثقة النموذج ليست نسبة الخطأ الحقيقية للصورة. هذا النموذج تجريبي وليس أداة تشخيص طبي.",
    font=("Arial", 9),
    fg=MUTED,
    bg=BG
).pack(pady=(0, 12))

root.mainloop()
