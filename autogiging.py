import time
import pyautogui
import tkinter as tk
from tkinter import ttk, Scale
import threading
import sys

class AutoClicker:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("AutoClicker")
        self.root.geometry("500x300")
        self.root.resizable(False, False)
        
        # Защита от закрытия окна
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        
        # Переменные
        self.clicking = False
        self.click_duration = 0.1
        self.click_interval = 0.5
        
        self.setup_ui()
        
    def setup_ui(self):
        # Основной фрейм
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Заголовок
        ttk.Label(main_frame, text="🖱️ AutoClicker", font=("Arial", 16, "bold")).grid(row=0, column=0, columnspan=3, pady=10)
        
        # Длительность клика
        ttk.Label(main_frame, text="Длительность клика (сек):").grid(row=1, column=0, sticky=tk.W, pady=5)
        self.duration_var = tk.DoubleVar(value=0.1)
        duration_scale = Scale(main_frame, from_=0.01, to=5.0, resolution=0.01, 
                              orient=tk.HORIZONTAL, variable=self.duration_var, length=300)
        duration_scale.grid(row=1, column=1, pady=5, padx=10)
        ttk.Label(main_frame, textvariable=self.duration_var).grid(row=1, column=2, padx=5)
        
        # Интервал между кликами
        ttk.Label(main_frame, text="Интервал между кликами (сек):").grid(row=2, column=0, sticky=tk.W, pady=5)
        self.interval_var = tk.DoubleVar(value=0.5)
        interval_scale = Scale(main_frame, from_=0.01, to=5.0, resolution=0.01, 
                              orient=tk.HORIZONTAL, variable=self.interval_var, length=300)
        interval_scale.grid(row=2, column=1, pady=5, padx=10)
        ttk.Label(main_frame, textvariable=self.interval_var).grid(row=2, column=2, padx=5)
        
        # Статус
        self.status_var = tk.StringVar(value="⏹️ Остановлен")
        ttk.Label(main_frame, text="Статус:").grid(row=3, column=0, sticky=tk.W, pady=10)
        status_label = ttk.Label(main_frame, textvariable=self.status_var, font=("Arial", 10, "bold"))
        status_label.grid(row=3, column=1, sticky=tk.W, pady=10)
        
        # Кнопка управления
        self.toggle_btn = ttk.Button(main_frame, text="▶️ Запустить (Insert)", command=self.toggle_clicker)
        self.toggle_btn.grid(row=4, column=0, columnspan=3, pady=15)
        
        # Кнопка выхода
        exit_btn = ttk.Button(main_frame, text="🚪 Выход (Esc)", command=self.safe_exit)
        exit_btn.grid(row=5, column=0, columnspan=3, pady=5)
        
        # Инструкция
        ttk.Label(main_frame, 
                 text="• Insert - вкл/выкл кликер\n• Настройте параметры перед запуском\n• Esc - выход из программы", 
                 justify=tk.LEFT).grid(row=6, column=0, columnspan=3, pady=10)
        
        # Привязка клавиш
        self.root.bind('<Insert>', lambda e: self.toggle_clicker())
        self.root.bind('<Escape>', lambda e: self.safe_exit())
        self.root.bind('<Control-q>', lambda e: self.safe_exit())
        
    def toggle_clicker(self):
        self.clicking = not self.clicking
        self.click_duration = self.duration_var.get()
        self.click_interval = self.interval_var.get()
        
        if self.clicking:
            self.status_var.set("▶️ Запущен")
            self.toggle_btn.config(text="⏹️ Остановить (Insert)")
        else:
            self.status_var.set("⏹️ Остановлен")
            self.toggle_btn.config(text="▶️ Запустить (Insert)")
    
    def run_autoclicker(self):
        """Фоновая функция автокликера"""
        while True:
            try:
                if self.clicking:
                    # Левый клик мыши
                    pyautogui.mouseDown(button='left')
                    time.sleep(self.click_duration)
                    pyautogui.mouseUp(button='left')
                    time.sleep(self.click_interval)
                else:
                    time.sleep(0.1)
            except:
                time.sleep(1)
    
    def safe_exit(self):
        """Безопасный выход из программы"""
        self.clicking = False
        self.root.quit()
        self.root.destroy()
        sys.exit(0)
        
    def on_closing(self):
        """Обработчик закрытия окна"""
        self.safe_exit()
    
    def run(self):
        """Запуск приложения"""
        # Запускаем фоновый кликер в отдельном потоке
        clicker_thread = threading.Thread(target=self.run_autoclicker, daemon=True)
        clicker_thread.start()
        
        # Запускаем главный цикл
        self.root.mainloop()

if __name__ == '__main__':
    print("🚀 AutoClicker запущен!")
    print("• Insert - включить/выключить кликер")
    print("• Esc - выход из программы")
    print("• Настройте параметры перед запуском")
    
    try:
        app = AutoClicker()
        app.run()
    except:
        print("Программа завершена")