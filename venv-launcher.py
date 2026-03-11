#!/usr/bin/env python3
# ═══════════════════════════════════════════════════════════
# Python Venv Launcher - Быстрый запуск виртуальных окружений
# Версия: 1.2 - Поиск по всей домашней директории
# Дата: 11 марта 2026
# ═══════════════════════════════════════════════════════════

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import os
import subprocess
import json
from pathlib import Path

class VenvLauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("🐍 Python Venv Launcher")
        self.root.geometry("750x650")
        self.root.minsize(600, 550)
        self.root.resizable(True, True)
        
        # Настройка стиля
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Цвета
        self.colors = {
            'bg': '#1e1e1e',
            'fg': '#ffffff',
            'accent': '#3776ab',  # Python blue
            'success': '#4caf50',
            'warning': '#ff9800',
        }
        
        self.root.configure(bg=self.colors['bg'])
        self.style.configure('TFrame', background=self.colors['bg'])
        self.style.configure('TLabel', background=self.colors['bg'], foreground=self.colors['fg'], font=('Arial', 10))
        self.style.configure('TButton', font=('Arial', 11, 'bold'), padding=10)
        self.style.configure('Header.TLabel', font=('Arial', 16, 'bold'), foreground=self.colors['accent'])
        self.style.configure('Accent.TButton', background=self.colors['accent'], foreground='white')
        self.style.configure('Success.TButton', background=self.colors['success'], foreground='white')
        
        # Конфиг файл
        self.config_file = os.path.expanduser("~/.config/venv-launcher/config.json")
        self.custom_paths = []
        self.load_config()
        
        self.create_widgets()
        self.scan_venvs()
        
    def load_config(self):
        """Загрузка конфигурации"""
        os.makedirs(os.path.dirname(self.config_file), exist_ok=True)
        if os.path.exists(self.config_file):
            try:
                with open(self.config_file, 'r') as f:
                    config = json.load(f)
                    self.custom_paths = config.get('custom_paths', [])
            except:
                self.custom_paths = []
                
    def save_config(self):
        """Сохранение конфигурации"""
        with open(self.config_file, 'w') as f:
            json.dump({'custom_paths': self.custom_paths}, f, indent=2)
            
    def create_widgets(self):
        # Заголовок
        header_frame = ttk.Frame(self.root)
        header_frame.pack(fill=tk.X, padx=20, pady=20)
        
        ttk.Label(header_frame, text="🐍 Python Venv Launcher", style='Header.TLabel').pack()
        ttk.Label(header_frame, text="Быстрый запуск виртуальных окружений", style='TLabel').pack()
        
        # Кнопки действий
        action_frame = ttk.Frame(self.root)
        action_frame.pack(fill=tk.X, padx=20, pady=10)
        
        self.btn_activate = ttk.Button(
            action_frame, 
            text="✅ Активировать окружение",
            command=self.show_venv_list,
            style='Success.TButton'
        )
        self.btn_activate.pack(side=tk.LEFT, padx=10, expand=True, fill=tk.X)
        
        self.btn_new_project = ttk.Button(
            action_frame,
            text="📁 Новый проект",
            command=self.create_new_project,
            style='Accent.TButton'
        )
        self.btn_new_project.pack(side=tk.LEFT, padx=10, expand=True, fill=tk.X)
        
        # Список окружений
        list_frame = ttk.LabelFrame(self.root, text="📋 Найденные окружения", padding=10)
        list_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        # Создаем Treeview для списка
        columns = ('name', 'path', 'python', 'type')
        self.tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=10)

        self.tree.heading('name', text='Название')
        self.tree.heading('path', text='Путь')
        self.tree.heading('python', text='Python')
        self.tree.heading('type', text='Тип')

        self.tree.column('name', width=150)
        self.tree.column('path', width=280)
        self.tree.column('python', width=80)
        self.tree.column('type', width=100)
        
        # Скроллбар
        scrollbar = ttk.Scrollbar(list_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        
        # Упакуем с фиксированным размером
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        # Привязка двойного клика
        self.tree.bind('<Double-Button-1>', self.on_double_click)
        
        # Кнопки управления
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(fill=tk.X, padx=20, pady=5)
        
        ttk.Button(btn_frame, text="🔄 Обновить список", command=self.scan_venvs).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="🗑️ Удалить из списка", command=self.remove_selected).pack(side=tk.LEFT, padx=5)
        ttk.Button(btn_frame, text="❓ Помощь", command=self.show_help).pack(side=tk.RIGHT, padx=5)
        ttk.Button(btn_frame, text="🚪 Выход", command=self.root.quit).pack(side=tk.RIGHT, padx=5)
        
        # Статус бар
        self.status_var = tk.StringVar(value="Готов")
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.pack(fill=tk.X, padx=20, pady=2)
        
    def scan_venvs(self):
        """Сканирование виртуальных окружений"""
        self.status_var.set("Сканирование...")
        self.root.update()
        
        # Очищаем список
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        venvs = []
        
        # Стандартные директории для поиска
        search_dirs = [
            os.path.expanduser("~"),  # Вся домашняя директория
        ]

        # Добавляем пользовательские пути (если есть)
        search_dirs.extend(self.custom_paths)
        
        # Поиск venv
        for search_dir in search_dirs:
            if os.path.exists(search_dir):
                venvs.extend(self.find_venvs(search_dir))
        
        # Заполняем список
        for venv in venvs:
            self.tree.insert('', tk.END, values=venv)
        
        count = len(venvs)
        self.status_var.set(f"Найдено окружений: {count}")
        
    def find_venvs(self, search_dir, max_depth=8):
        """Поиск всех типов виртуальных окружений Python"""
        venvs = []
        search_path = Path(search_dir)
        found_paths = set()  # Для предотвращения дубликатов

        # Директории для исключения из поиска
        exclude_dirs = {
            '.git', '.svn', '.hg',  # Системы контроля версий
            'node_modules', '__pycache__', '.cache',  # Кэш и зависимости
            '.npm', '.yarn', '.pip',  # Менеджеры пакетов
            'venv', '.venv', 'env', '.env',  # Виртуальные окружения (чтобы не заходить внутрь)
            'dist', 'build', '.eggs',  # Сборка Python
            '.tox', '.nox',  # Тестирование
            '.idea', '.vscode',  # IDE
            'vendor', 'bundle',  # Ruby/PHP зависимости
        }

        try:
            # 1. Ищем все activate скрипты (venv, virtualenv, conda, pipenv, poetry)
            for activate_path in search_path.rglob("bin/activate"):
                # Пропускаем исключённые директории
                if any(excl in str(activate_path) for excl in exclude_dirs):
                    continue

                depth = len(activate_path.relative_to(search_path).parts) - 2
                if depth <= max_depth:
                    venv_path = activate_path.parent.parent
                    if str(venv_path) not in found_paths:
                        # Пропускаем .hatch/env/* - они обрабатываются отдельно
                        if ".hatch/env/" in str(venv_path):
                            continue
                        found_paths.add(str(venv_path))
                        venv_type = self._detect_venv_type(venv_path)
                        venv_info = self._create_venv_info(venv_path, search_path, venv_type)
                        if venv_info:
                            venvs.append(venv_info)

            # 2. Ищем .venv директории (для проектов без activate в корне)
            for venv_dir in search_path.rglob(".venv"):
                # Пропускаем исключённые директории
                if any(excl in str(venv_dir) for excl in exclude_dirs):
                    continue
                activate_path = venv_dir / "bin" / "activate"
                if activate_path.exists():
                    depth = len(list(venv_dir.relative_to(search_path).parents)) - 1
                    if depth <= max_depth and str(venv_dir) not in found_paths:
                        found_paths.add(str(venv_dir))
                        venv_type = self._detect_venv_type(venv_dir)
                        python_version = self.get_python_version(venv_dir)
                        rel_path = str(venv_dir).replace(os.path.expanduser("~"), "~")
                        venv_name = f".venv ({venv_dir.parent.name})"
                        venvs.append((venv_name, rel_path, python_version, venv_type))

            # 3. Ищем conda окружения по conda-meta
            for conda_meta in search_path.rglob("conda-meta"):
                # Пропускаем исключённые директории
                if any(excl in str(conda_meta) for excl in exclude_dirs):
                    continue
                venv_path = conda_meta.parent
                activate_path = venv_path / "bin" / "activate"
                if activate_path.exists() and str(venv_path) not in found_paths:
                    depth = len(conda_meta.relative_to(search_path).parts) - 1
                    if depth <= max_depth:
                        found_paths.add(str(venv_path))
                        venv_info = self._create_venv_info(venv_path, search_path, "conda")
                        if venv_info:
                            venvs.append(venv_info)

            # 4. Ищем hatch окружения
            for hatch_dir in search_path.rglob(".hatch"):
                # Пропускаем исключённые директории
                if any(excl in str(hatch_dir) for excl in exclude_dirs):
                    continue
                if hatch_dir.is_dir():
                    hatch_env = hatch_dir / "env"
                    if hatch_env.is_dir():
                        for env_dir in hatch_env.iterdir():
                            if env_dir.is_dir():
                                activate_path = env_dir / "bin" / "activate"
                                if activate_path.exists() and str(env_dir) not in found_paths:
                                    found_paths.add(str(env_dir))
                                    venv_info = self._create_venv_info(env_dir, search_path, "hatch")
                                    if venv_info:
                                        venvs.append(venv_info)

        except Exception as e:
            print(f"Ошибка сканирования {search_dir}: {e}")

        return venvs

    def _is_poetry_project(self, pyproject_path):
        """Проверка, является ли проект Poetry проектом"""
        try:
            with open(pyproject_path, 'r') as f:
                content = f.read()
                return '[tool.poetry]' in content
        except:
            return False

    def _create_venv_info(self, venv_path, search_path, venv_type="venv"):
        """Создание информации об окружении"""
        try:
            venv_name = venv_path.name
            python_version = self.get_python_version(venv_path)
            rel_path = str(venv_path).replace(os.path.expanduser("~"), "~")
            return (venv_name, rel_path, python_version, venv_type)
        except:
            return None
    
    def _detect_venv_type(self, venv_path):
        """Определение типа виртуального окружения"""
        # Проверка на conda
        if (venv_path / "conda-meta").exists():
            return "conda"
        # Проверка на pipenv
        if (venv_path.parent / "Pipfile").exists():
            return "pipenv"
        # Проверка на poetry
        pyproject = venv_path.parent / "pyproject.toml"
        if pyproject.exists() and self._is_poetry_project(pyproject):
            return "poetry"
        # Проверка на uv
        if (venv_path.parent / "uv.lock").exists():
            return "uv"
        # Проверка на hatch
        if ".hatch" in str(venv_path):
            return "hatch"
        return "venv"
    
    def get_python_version(self, venv_path):
        """Определение версии Python в venv"""
        try:
            python_bin = venv_path / "bin" / "python"
            if python_bin.exists():
                result = subprocess.run(
                    [str(python_bin), "--version"],
                    capture_output=True,
                    text=True,
                    timeout=5
                )
                return result.stderr.strip().split()[-1] if result.stderr else result.stdout.strip().split()[-1]
        except:
            pass
        return "?"
    
    def show_venv_list(self):
        """Показать список окружений (уже отображается в дереве)"""
        selected = self.tree.selection()
        if selected:
            self.open_terminal_for_selected(selected[0])
        else:
            messagebox.showinfo(
                "Информация",
                "Дважды кликните на окружение в списке или выберите и нажмите Enter"
            )
    
    def on_double_click(self, event):
        """Обработка двойного клика"""
        selection = self.tree.selection()
        if selection:
            self.open_terminal_for_selected(selection[0])
    
    def open_terminal_for_selected(self, item_id):
        """Открытие терминала для выбранного окружения"""
        values = self.tree.item(item_id, 'values')
        if values:
            venv_name, venv_path, python_version, venv_type = values
            # Разворачиваем ~ обратно в полный путь
            full_path = os.path.expanduser(venv_path)
            self.open_terminal(full_path)
    
    def open_terminal(self, venv_path):
        """Открытие терминала с активированным окружением"""
        activate_script = os.path.join(venv_path, "bin", "activate")
        
        if not os.path.exists(activate_script):
            messagebox.showerror("Ошибка", f"Activate скрипт не найден:\n{activate_script}")
            return
        
        # Рабочая директория - родительская от venv
        work_dir = os.path.dirname(venv_path)
        
        # Получаем имя venv для prompt
        venv_name = os.path.basename(venv_path)
        
        # Определяем терминал
        terminal = self.detect_terminal()
        
        if terminal:
            # Разные подходы для разных терминалов
            if terminal == 'gnome-terminal':
                # Создаём временный скрипт для активации
                script_content = f'''#!/bin/bash
source '{activate_script}'
export PS1="({venv_name}) \\u@\\h:\\w$ "
echo ""
echo "🐍 Python:"
python3 --version
echo "📁 Dir:"
pwd
echo "✅ Venv activated!"
echo ""
'''
                # Записываем временный скрипт
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
                    f.write(script_content)
                    temp_script = f.name
                
                os.chmod(temp_script, 0o755)
                
                cmd = [
                    'gnome-terminal',
                    '--working-directory=' + work_dir,
                    '--',
                    'bash', '--init-file', temp_script, '-i'
                ]
            elif terminal == 'konsole':
                script_content = f'''#!/bin/bash
source '{activate_script}'
export PS1="({venv_name}) \\u@\\h:\\w$ "
echo ""
echo "🐍 Python:"
python3 --version
echo "📁 Dir:"
pwd
echo "✅ Venv activated!"
echo ""
'''
                import tempfile
                with tempfile.NamedTemporaryFile(mode='w', suffix='.sh', delete=False) as f:
                    f.write(script_content)
                    temp_script = f.name
                os.chmod(temp_script, 0o755)
                
                cmd = [
                    'konsole',
                    '--workdir', work_dir,
                    '-e', 'bash', '--init-file', temp_script, '-i'
                ]
            else:
                # Общий подход для других терминалов
                cmd = [
                    'gnome-terminal',
                    '--working-directory=' + work_dir,
                    '--',
                    'bash', '-c',
                    f"source '{activate_script}' && export PS1='({venv_name}) \\u@\\h:\\w$ ' && echo '' && echo '🐍 Python:' && python3 --version && echo '📁 Dir:' && pwd && echo '✅ Venv activated!' && echo '' && bash"
                ]
            
            try:
                if isinstance(cmd, list):
                    subprocess.Popen(cmd)
                else:
                    subprocess.Popen(cmd, shell=True)
                self.status_var.set(f"Открыт терминал: {work_dir}")
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось открыть терминал:\n{e}")
        else:
            messagebox.showerror(
                "Ошибка",
                "Терминал не найден!\n\nУстановите gnome-terminal или другой терминал."
            )
    
    def detect_terminal(self):
        """Определение доступного терминала"""
        terminals = ['gnome-terminal', 'konsole', 'xfce4-terminal', 'xterm', 'alacritty']
        for term in terminals:
            if subprocess.run(['which', term], capture_output=True).returncode == 0:
                return term
        return None
    
    def add_custom_path(self):
        """Добавление пользовательского пути"""
        path = filedialog.askdirectory(
            title="Выберите директорию для поиска venv",
            initialdir=os.path.expanduser("~")
        )
        
        if path:
            if path not in self.custom_paths:
                self.custom_paths.append(path)
                self.save_config()
                self.scan_venvs()
                self.status_var.set(f"Добавлен путь: {path}")
            else:
                messagebox.showinfo("Информация", "Этот путь уже добавлен")
    
    def create_new_project(self):
        """Создание нового проекта с venv"""
        # Диалог создания проекта
        dialog = tk.Toplevel(self.root)
        dialog.title("📁 Новый Python проект")
        dialog.geometry("550x320")
        dialog.configure(bg=self.colors['bg'])
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Фрейм для центрирования контента
        content_frame = ttk.Frame(dialog, padding=20)
        content_frame.pack(fill=tk.BOTH, expand=True)
        
        # Название проекта
        name_frame = ttk.Frame(content_frame)
        name_frame.pack(fill=tk.X, pady=8)
        
        ttk.Label(name_frame, text="Название проекта:", style='TLabel', width=20).pack(side=tk.LEFT)
        
        name_entry = ttk.Entry(name_frame, width=35)
        name_entry.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
        name_entry.insert(0, "my-project")
        
        # Директория
        dir_frame = ttk.Frame(content_frame)
        dir_frame.pack(fill=tk.X, pady=8)
        
        ttk.Label(dir_frame, text="Директория:", style='TLabel', width=20).pack(side=tk.LEFT)
        
        dir_entry_frame = ttk.Frame(dir_frame)
        dir_entry_frame.pack(side=tk.LEFT, padx=10, fill=tk.X, expand=True)
        
        dir_entry = ttk.Entry(dir_entry_frame, width=35)
        dir_entry.pack(side=tk.LEFT, fill=tk.X, expand=True)
        dir_entry.insert(0, os.path.expanduser("~/projects"))
        
        def browse_dir():
            path = filedialog.askdirectory(
                title="Выберите директорию для проекта",
                initialdir=os.path.expanduser("~")
            )
            if path:
                dir_entry.delete(0, tk.END)
                dir_entry.insert(0, path)
        
        ttk.Button(dir_entry_frame, text="📂", command=browse_dir, width=3).pack(side=tk.LEFT, padx=5)
        
        # Версия Python
        python_frame = ttk.LabelFrame(content_frame, text="Версия Python", padding=10)
        python_frame.pack(fill=tk.X, pady=15)
        
        python_var = tk.StringVar(value="python3")
        
        ttk.Radiobutton(python_frame, text="python3 (системный)", variable=python_var, value="python3").pack(side=tk.LEFT, padx=15)
        ttk.Radiobutton(python_frame, text="python3.12", variable=python_var, value="python3.12").pack(side=tk.LEFT, padx=15)
        ttk.Radiobutton(python_frame, text="python3.11", variable=python_var, value="python3.11").pack(side=tk.LEFT, padx=15)
        
        # Кнопки
        btn_frame = ttk.Frame(content_frame)
        btn_frame.pack(pady=20)
        
        def create_project():
            project_name = name_entry.get().strip()
            project_dir = dir_entry.get().strip()
            python_version = python_var.get()
            
            if not project_name:
                messagebox.showerror("Ошибка", "Введите название проекта!")
                return
            
            # Полный путь к проекту
            full_path = os.path.join(project_dir, project_name)
            
            # Создаём директорию
            try:
                os.makedirs(full_path, exist_ok=True)
            except Exception as e:
                messagebox.showerror("Ошибка", f"Не удалось создать директорию:\n{e}")
                return
            
            # Путь к venv
            venv_path = os.path.join(full_path, "venv")
            
            # Показываем прогресс
            progress_label = ttk.Label(dialog, text="⏳ Создание venv...", style='TLabel')
            progress_label.pack(pady=10)
            dialog.update()
            
            # Создаём venv
            import subprocess
            try:
                result = subprocess.run(
                    [python_version, "-m", "venv", venv_path],
                    capture_output=True,
                    text=True,
                    timeout=60
                )
                
                if result.returncode != 0:
                    messagebox.showerror("Ошибка", f"Не удалось создать venv:\n{result.stderr}")
                    dialog.destroy()
                    return
                    
            except subprocess.TimeoutExpired:
                messagebox.showerror("Ошибка", "Превышено время создания venv")
                dialog.destroy()
                return
            except Exception as e:
                messagebox.showerror("Ошибка", f"Ошибка при создании venv:\n{e}")
                dialog.destroy()
                return
            
            dialog.destroy()
            
            # Открываем терминал
            messagebox.showinfo("Успех", f"Проект создан:\n{full_path}\n\nОткрываю терминал...")
            
            # Открываем терминал с активированным venv
            self.open_terminal(venv_path)
        
        ttk.Button(btn_frame, text="✅ Создать", command=create_project, width=15).pack(side=tk.LEFT, padx=10)
        ttk.Button(btn_frame, text="❌ Отмена", command=dialog.destroy, width=15).pack(side=tk.LEFT, padx=10)
    
    def remove_selected(self):
        """Удаление выбранного элемента"""
        # Это удаляет из списка отображения, но не из файловой системы
        selection = self.tree.selection()
        if selection:
            if messagebox.askyesno("Подтверждение", "Удалить из списка?"):
                for item in selection:
                    self.tree.delete(item)
                self.status_var.set("Элемент удалён из списка")
    
    def show_help(self):
        """Показать справку"""
        help_text = """
🐍 Python Venv Launcher - Справка

✅ Поддерживаемые типы окружений:
  • venv - стандартные python -m venv
  • virtualenv - классические окружения
  • conda - Miniconda/Anaconda окружения
  • pipenv - Pipenv проекты
  • poetry - Poetry проекты
  • hatch - Hatch окружения

✅ Активировать окружение:
  • Дважды кликните на окружение в списке
  • Или выберите и нажмите Enter
  • Откроется терминал с активированным venv

📁 Новый проект:
  • Введите название проекта
  • Выберите директорию
  • Выберите версию Python
  • Нажмите "Создать"
  • Откроется терминал с новым venv!

🔄 Обновить список:
  • Пересканировать все директории
  • Найти новые окружения

🗑️ Удалить из списка:
  • Удаляет только из отображения
  • Не удаляет файлы окружения

📋 Стандартные директории:
  • ~/projects
  • ~/dev
  • ~/workspace
  • ~/code
  • + ваши пользовательские пути

⌨️ Горячие клавиши:
  • Enter - открыть выбранное
  • F5 - обновить список
  • Ctrl+Q - выход
"""

        help_window = tk.Toplevel(self.root)
        help_window.title("❓ Помощь")
        help_window.geometry("550x450")
        help_window.configure(bg=self.colors['bg'])

        help_label = ttk.Label(help_window, text=help_text, style='TLabel', justify=tk.LEFT)
        help_label.pack(padx=10, pady=10)

        ttk.Button(help_window, text="Закрыть", command=help_window.destroy).pack(pady=10)


def main():
    root = tk.Tk()
    app = VenvLauncher(root)
    
    # Привязка клавиш
    root.bind('<Return>', lambda e: app.show_venv_list())
    root.bind('<F5>', lambda e: app.scan_venvs())
    root.bind('<Control-q>', lambda e: root.quit())
    
    root.mainloop()


if __name__ == "__main__":
    main()
