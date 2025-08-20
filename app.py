# -*- coding: utf-8 -*-

"""
Приложение для проведения опроса покупателей и сбора данных по "витрине типичности".
Автор: Gemini AI
Дата: 20.08.2025

Инструкция:
1. Сохраните этот код в файл с именем app.py.
2. Запустите файл (требуется установленный Python 3).
3. Заполните данные на одной из вкладок.
4. Нажмите "Сохранить" для соответствующей вкладки.
5. Данные будут сохранены в файлы 'Opros_Polska_Rezultaty_Survey.csv' и 'Opros_Polska_Rezultaty_Checklist.csv'
   в той же папке, где находится скрипт.
6. Форма автоматически очистится для следующего респондента.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import csv
import os
from datetime import datetime
import uuid

class SurveyApp(tk.Tk):
    """
    Главный класс приложения для опроса.
    """
    def __init__(self):
        super().__init__()
        self.title("Приложение для сбора данных по исследованию упаковки")
        self.geometry("850x750")

        # --- Переменные для хранения ответов ---
        self._init_survey_vars()
        self._init_checklist_vars()

        # --- Создание интерфейса ---
        notebook = ttk.Notebook(self)
        notebook.pack(pady=10, padx=10, fill="both", expand=True)

        survey_frame = ttk.Frame(notebook, padding="10")
        checklist_frame = ttk.Frame(notebook, padding="10")

        notebook.add(survey_frame, text='Опрос покупателей')
        notebook.add(checklist_frame, text='Чек-лист «витрины типичности»')

        self._create_survey_widgets(survey_frame)
        self._create_checklist_widgets(checklist_frame)

    def _init_survey_vars(self):
        """Инициализация переменных для вкладки опроса."""
        self.age_var = tk.StringVar()
        self.frequency_var = tk.StringVar()
        self.location_supermarket_var = tk.BooleanVar()
        self.location_discounter_var = tk.BooleanVar()
        self.location_local_store_var = tk.BooleanVar()
        self.location_online_var = tk.BooleanVar()
        self.known_brands_var = tk.StringVar()
        self.recognize_tarczynski_var = tk.StringVar()
        self.recognize_saltowski_var = tk.StringVar()
        self.associations_var = tk.StringVar()
        self.belongs_to_producer_var = tk.StringVar()
        self.which_producer_var = tk.StringVar()
        self.similarity_var = tk.StringVar()
        self.main_difference_var = tk.StringVar()
        self.can_distinguish_var = tk.StringVar()
        self.orange_assoc_var = tk.StringVar()
        self.orange_assoc_other_var = tk.StringVar()
        self.orange_white_assoc_var = tk.StringVar()
        self.orange_white_assoc_other_var = tk.StringVar()
        self.brand_importance_var = tk.StringVar()

    def _init_checklist_vars(self):
        """Инициализация переменных для вкладки чек-листа."""
        self.checklist_store_name_var = tk.StringVar()
        self.checklist_address_var = tk.StringVar()
        self.checklist_date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        self.checklist_competitor_colors_var = tk.StringVar()
        self.checklist_branding_dominance_var = tk.StringVar()
        self.checklist_package_form_var = tk.StringVar()
        self.checklist_shelf_position_var = tk.StringVar()
        self.checklist_researcher_comments_var = tk.StringVar()

    def _create_survey_widgets(self, parent_frame):
        """Создание виджетов для вкладки опроса."""
        # --- Блок 1: Общая информация ---
        block1 = ttk.LabelFrame(parent_frame, text="Блок 1. Общая информация о покупателе", padding="10")
        block1.pack(fill="x", expand="yes", padx=5, pady=5)
        
        ttk.Label(block1, text="1. Ваш возраст:").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Combobox(block1, textvariable=self.age_var, values=["18–24", "25–34", "35–44", "45–54", "55+"]).grid(row=0, column=1, sticky="ew")

        ttk.Label(block1, text="2. Как часто покупаете мясные закуски?").grid(row=1, column=0, sticky="w", pady=2)
        ttk.Combobox(block1, textvariable=self.frequency_var, values=["1–2 раза в неделю", "Раз в месяц", "Реже", "Никогда"]).grid(row=1, column=1, sticky="ew")

        ttk.Label(block1, text="3. Где чаще всего покупаете?").grid(row=2, column=0, sticky="w", pady=2)
        loc_frame = ttk.Frame(block1)
        loc_frame.grid(row=2, column=1, sticky="w")
        ttk.Checkbutton(loc_frame, text="Супермаркет", variable=self.location_supermarket_var).pack(side="left")
        ttk.Checkbutton(loc_frame, text="Дискаунтер", variable=self.location_discounter_var).pack(side="left")
        ttk.Checkbutton(loc_frame, text="Магазин у дома", variable=self.location_local_store_var).pack(side="left")
        ttk.Checkbutton(loc_frame, text="Онлайн", variable=self.location_online_var).pack(side="left")

        # --- Блок 2: Узнаваемость брендов ---
        block2 = ttk.LabelFrame(parent_frame, text="Блок 2. Узнаваемость брендов", padding="10")
        block2.pack(fill="x", expand="yes", padx=5, pady=5)
        
        ttk.Label(block2, text="4. Какие марки мясных закусок Вы знаете?").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Entry(block2, textvariable=self.known_brands_var, width=50).grid(row=0, column=1, sticky="ew")

        ttk.Label(block2, text="5. Узнаёте ли Вы бренд Tarczyński?").grid(row=1, column=0, sticky="w", pady=2)
        tar_frame = ttk.Frame(block2)
        tar_frame.grid(row=1, column=1, sticky="w")
        ttk.Radiobutton(tar_frame, text="Да", variable=self.recognize_tarczynski_var, value="Да").pack(side="left")
        ttk.Radiobutton(tar_frame, text="Нет", variable=self.recognize_tarczynski_var, value="Нет").pack(side="left")

        ttk.Label(block2, text="6. Узнаёте ли Вы бренд Saltowski?").grid(row=2, column=0, sticky="w", pady=2)
        sal_frame = ttk.Frame(block2)
        sal_frame.grid(row=2, column=1, sticky="w")
        ttk.Radiobutton(sal_frame, text="Да", variable=self.recognize_saltowski_var, value="Да").pack(side="left")
        ttk.Radiobutton(sal_frame, text="Нет", variable=self.recognize_saltowski_var, value="Нет").pack(side="left")

        # --- Блок 3: Восприятие упаковки ---
        block3 = ttk.LabelFrame(parent_frame, text="Блок 3. Восприятие упаковки", padding="10")
        block3.pack(fill="x", expand="yes", padx=5, pady=5)
        
        ttk.Label(block3, text="7. Какие ассоциации вызывает эта упаковка?").grid(row=0, column=0, sticky="w", pady=2)
        ttk.Entry(block3, textvariable=self.associations_var, width=50).grid(row=0, column=1, sticky="ew")

        ttk.Label(block3, text="8. Принадлежит ли упаковка определённому производителю?").grid(row=1, column=0, sticky="w", pady=2)
        belongs_frame = ttk.Frame(block3)
        belongs_frame.grid(row=1, column=1, sticky="w")
        ttk.Radiobutton(belongs_frame, text="Да", variable=self.belongs_to_producer_var, value="Да").pack(side="left")
        ttk.Radiobutton(belongs_frame, text="Нет", variable=self.belongs_to_producer_var, value="Нет").pack(side="left")
        
        ttk.Label(block3, text="9. Если «Да», то какому именно?").grid(row=2, column=0, sticky="w", pady=2)
        ttk.Entry(block3, textvariable=self.which_producer_var, width=50).grid(row=2, column=1, sticky="ew")
        
        ttk.Label(block3, text="10. Считаете ли Вы эти упаковки:").grid(row=3, column=0, sticky="w", pady=2)
        sim_frame = ttk.Frame(block3)
        sim_frame.grid(row=3, column=1, sticky="w")
        ttk.Radiobutton(sim_frame, text="Очень похожими", variable=self.similarity_var, value="Очень похожими").pack(side="left")
        ttk.Radiobutton(sim_frame, text="Отчасти похожими", variable=self.similarity_var, value="Отчасти похожими").pack(side="left")
        ttk.Radiobutton(sim_frame, text="Совсем не похожими", variable=self.similarity_var, value="Совсем не похожими").pack(side="left")

        ttk.Label(block3, text="11. Главное отличие упаковок?").grid(row=4, column=0, sticky="w", pady=2)
        ttk.Entry(block3, textvariable=self.main_difference_var, width=50).grid(row=4, column=1, sticky="ew")

        ttk.Label(block3, text="12. Смогли бы отличить на полке?").grid(row=5, column=0, sticky="w", pady=2)
        dist_frame = ttk.Frame(block3)
        dist_frame.grid(row=5, column=1, sticky="w")
        ttk.Radiobutton(dist_frame, text="Да, легко", variable=self.can_distinguish_var, value="Да, легко").pack(side="left")
        ttk.Radiobutton(dist_frame, text="Иногда могу перепутать", variable=self.can_distinguish_var, value="Иногда могу перепутать").pack(side="left")
        ttk.Radiobutton(dist_frame, text="Нет, перепутал бы", variable=self.can_distinguish_var, value="Нет, перепутал бы").pack(side="left")


        # --- Блок 4: Secondary meaning ---
        block4 = ttk.LabelFrame(parent_frame, text="Блок 4. Secondary meaning", padding="10")
        block4.pack(fill="x", expand="yes", padx=5, pady=5)
        
        ttk.Label(block4, text="13. С какой маркой связываете оранжевый цвет?").grid(row=0, column=0, sticky="w", pady=2)
        assoc1_frame = ttk.Frame(block4)
        assoc1_frame.grid(row=0, column=1, sticky="w")
        ttk.Radiobutton(assoc1_frame, text="Tarczyński", variable=self.orange_assoc_var, value="Tarczyński").pack(side="left")
        ttk.Radiobutton(assoc1_frame, text="Другой бренд:", variable=self.orange_assoc_var, value="Другой").pack(side="left")
        ttk.Entry(assoc1_frame, textvariable=self.orange_assoc_other_var, width=15).pack(side="left")
        ttk.Radiobutton(assoc1_frame, text="Ни с каким", variable=self.orange_assoc_var, value="Ни с каким").pack(side="left")

        ttk.Label(block4, text="14. С какой маркой связываете 'оранжевый + белый'?").grid(row=1, column=0, sticky="w", pady=2)
        assoc2_frame = ttk.Frame(block4)
        assoc2_frame.grid(row=1, column=1, sticky="w")
        ttk.Radiobutton(assoc2_frame, text="Tarczyński", variable=self.orange_white_assoc_var, value="Tarczyński").pack(side="left")
        ttk.Radiobutton(assoc2_frame, text="Другой бренд:", variable=self.orange_white_assoc_var, value="Другой").pack(side="left")
        ttk.Entry(assoc2_frame, textvariable=self.orange_white_assoc_other_var, width=15).pack(side="left")
        ttk.Radiobutton(assoc2_frame, text="Ни с каким", variable=self.orange_white_assoc_var, value="Ни с каким").pack(side="left")

        ttk.Label(block4, text="15. Значение названия бренда при выборе?").grid(row=2, column=0, sticky="w", pady=2)
        ttk.Combobox(block4, textvariable=self.brand_importance_var, values=["Очень важно", "Средне важно", "Не важно"]).grid(row=2, column=1, sticky="ew", pady=2)

        # --- Кнопка сохранения ---
        save_button = ttk.Button(parent_frame, text="Сохранить результаты опроса и очистить", command=self._save_survey_data)
        save_button.pack(pady=15)

    def _create_checklist_widgets(self, parent_frame):
        """Создание виджетов для вкладки чек-листа."""
        block = ttk.LabelFrame(parent_frame, text="Данные для чек-листа", padding="10")
        block.pack(fill="both", expand="yes", padx=5, pady=5)
        
        ttk.Label(block, text="1. Название магазина:").grid(row=0, column=0, sticky="w", pady=5)
        ttk.Entry(block, textvariable=self.checklist_store_name_var, width=60).grid(row=0, column=1, sticky="ew")

        ttk.Label(block, text="Адрес:").grid(row=1, column=0, sticky="w", pady=5)
        ttk.Entry(block, textvariable=self.checklist_address_var, width=60).grid(row=1, column=1, sticky="ew")

        ttk.Label(block, text="Дата:").grid(row=2, column=0, sticky="w", pady=5)
        ttk.Entry(block, textvariable=self.checklist_date_var, width=60).grid(row=2, column=1, sticky="ew")
        
        ttk.Label(block, text="2. Цветовые решения конкурентов (описание):").grid(row=3, column=0, sticky="nw", pady=5)
        ttk.Entry(block, textvariable=self.checklist_competitor_colors_var, width=60).grid(row=3, column=1, sticky="ew")
        
        ttk.Label(block, text="3. Брендинг (крупно ли указан бренд, доминирует ли?):").grid(row=4, column=0, sticky="nw", pady=5)
        ttk.Entry(block, textvariable=self.checklist_branding_dominance_var, width=60).grid(row=4, column=1, sticky="ew")

        ttk.Label(block, text="4. Форма упаковки (описание отличий):").grid(row=5, column=0, sticky="nw", pady=5)
        ttk.Entry(block, textvariable=self.checklist_package_form_var, width=60).grid(row=5, column=1, sticky="ew")

        ttk.Label(block, text="5. Расположение на полке (описание):").grid(row=6, column=0, sticky="nw", pady=5)
        ttk.Entry(block, textvariable=self.checklist_shelf_position_var, width=60).grid(row=6, column=1, sticky="ew")

        ttk.Label(block, text="6. Комментарии исследователя (первое впечатление, уникальные элементы):").grid(row=7, column=0, sticky="nw", pady=5)
        comments_text = tk.Text(block, height=5, width=60)
        comments_text.grid(row=7, column=1, sticky="ew")
        self.checklist_researcher_comments_widget = comments_text # Сохраняем ссылку на виджет

        save_button = ttk.Button(parent_frame, text="Сохранить данные чек-листа и очистить", command=self._save_checklist_data)
        save_button.pack(pady=15)

    def _save_survey_data(self):
        """Сохранение данных опроса в CSV файл."""
        filename = "Opros_Polska_Rezultaty_Survey.csv"
        
        locations = []
        if self.location_supermarket_var.get(): locations.append("Супермаркет")
        if self.location_discounter_var.get(): locations.append("Дискаунтер")
        if self.location_local_store_var.get(): locations.append("Магазин у дома")
        if self.location_online_var.get(): locations.append("Онлайн")

        data = {
            "record_id": str(uuid.uuid4()),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "age": self.age_var.get(),
            "frequency": self.frequency_var.get(),
            "locations": ", ".join(locations),
            "known_brands": self.known_brands_var.get(),
            "recognize_tarczynski": self.recognize_tarczynski_var.get(),
            "recognize_saltowski": self.recognize_saltowski_var.get(),
            "associations": self.associations_var.get(),
            "belongs_to_producer": self.belongs_to_producer_var.get(),
            "which_producer": self.which_producer_var.get(),
            "similarity": self.similarity_var.get(),
            "main_difference": self.main_difference_var.get(),
            "can_distinguish": self.can_distinguish_var.get(),
            "orange_assoc": self.orange_assoc_var.get() if self.orange_assoc_var.get() != "Другой" else f"Другой: {self.orange_assoc_other_var.get()}",
            "orange_white_assoc": self.orange_white_assoc_var.get() if self.orange_white_assoc_var.get() != "Другой" else f"Другой: {self.orange_white_assoc_other_var.get()}",
            "brand_importance": self.brand_importance_var.get()
        }

        headers = list(data.keys())
        
        file_exists = os.path.isfile(filename)
        
        try:
            with open(filename, 'a', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=headers)
                if not file_exists:
                    writer.writeheader()
                writer.writerow(data)
            
            messagebox.showinfo("Успех", f"Данные опроса успешно сохранены в файл:\n{filename}")
            self._clear_survey_form()
        except IOError:
            messagebox.showerror("Ошибка", f"Не удалось записать данные в файл. Проверьте права доступа к папке.")

    def _save_checklist_data(self):
        """Сохранение данных чек-листа в CSV файл."""
        filename = "Opros_Polska_Rezultaty_Checklist.csv"
        
        data = {
            "record_id": str(uuid.uuid4()),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "store_name": self.checklist_store_name_var.get(),
            "address": self.checklist_address_var.get(),
            "date": self.checklist_date_var.get(),
            "competitor_colors": self.checklist_competitor_colors_var.get(),
            "branding_dominance": self.checklist_branding_dominance_var.get(),
            "package_form": self.checklist_package_form_var.get(),
            "shelf_position": self.checklist_shelf_position_var.get(),
            "researcher_comments": self.checklist_researcher_comments_widget.get("1.0", "end-1c")
        }
        
        headers = list(data.keys())
        file_exists = os.path.isfile(filename)

        try:
            with open(filename, 'a', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=headers)
                if not file_exists:
                    writer.writeheader()
                writer.writerow(data)
            
            messagebox.showinfo("Успех", f"Данные чек-листа успешно сохранены в файл:\n{filename}")
            self._clear_checklist_form()
        except IOError:
            messagebox.showerror("Ошибка", f"Не удалось записать данные в файл. Проверьте права доступа к папке.")

    def _clear_survey_form(self):
        """Очистка полей формы опроса."""
        for var in [self.age_var, self.frequency_var, self.known_brands_var, self.recognize_tarczynski_var,
                    self.recognize_saltowski_var, self.associations_var, self.belongs_to_producer_var,
                    self.which_producer_var, self.similarity_var, self.main_difference_var, self.can_distinguish_var,
                    self.orange_assoc_var, self.orange_assoc_other_var, self.orange_white_assoc_var,
                    self.orange_white_assoc_other_var, self.brand_importance_var]:
            var.set("")
        
        for var in [self.location_supermarket_var, self.location_discounter_var, self.location_local_store_var,
                    self.location_online_var]:
            var.set(False)

    def _clear_checklist_form(self):
        """Очистка полей формы чек-листа."""
        for var in [self.checklist_store_name_var, self.checklist_address_var, self.checklist_competitor_colors_var,
                    self.checklist_branding_dominance_var, self.checklist_package_form_var, self.checklist_shelf_position_var]:
            var.set("")
        
        self.checklist_date_var.set(datetime.now().strftime("%Y-%m-%d"))
        self.checklist_researcher_comments_widget.delete("1.0", "end")


if __name__ == "__main__":
    app = SurveyApp()
    app.mainloop()