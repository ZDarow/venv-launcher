# 🐍 Python Venv Launcher

**Быстрый запуск виртуальных Python окружений**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux-orange.svg)](https://linux.org)

---

## 📖 Описание

**Venv Launcher** — это GUI приложение для быстрого управления виртуальными окружениями Python.

### Возможности:

- ✅ **Автоматическое обнаружение** всех типов окружений (venv, virtualenv, conda, pipenv, poetry, hatch)
- ✅ **Быстрый запуск** терминала с активированным venv
- ✅ **Создание новых проектов** с venv в один клик
- ✅ **Поиск по всей домашней директории** (`~/`)
- ✅ **Тёмная тема** для комфортной работы
- ✅ **Определение типа окружения** с отображением в интерфейсе
- ✅ **Исключение системных директорий** из поиска

### Поддерживаемые типы окружений:

| Тип | Описание |
|-----|----------|
| **venv** | Стандартные `python -m venv` окружения |
| **virtualenv** | Классические окружения virtualenv |
| **conda** | Miniconda/Anaconda окружения |
| **pipenv** | Pipenv проекты (.venv в проекте) |
| **poetry** | Poetry проекты (.venv с pyproject.toml) |
| **hatch** | Hatch окружения (.hatch/env/*) |

---

## 📸 Скриншоты

### Главное окно

![Главное окно](screenshots/main.png)

### Создание нового проекта

![Новый проект](screenshots/new-project.png)

---

## 🚀 Быстрый старт

### Установка

```bash
# Клонируйте репозиторий
git clone https://github.com/ZDarow/venv-launcher.git
cd venv-launcher

# Сделайте скрипт исполняемым
chmod +x venv-launcher.py

# (Опционально) Установите .desktop файл
cp venv-launcher.desktop ~/.local/share/applications/
```

### Запуск

```bash
# Из терминала
python3 venv-launcher.py

# Или через меню приложений (после установки .desktop)
🐍 Python Venv Launcher
```

---

## 📋 Использование

### Активация существующего окружения

1. Откройте приложение
2. Найдите нужное окружение в списке
3. **Дважды кликните** на нём
4. Терминал откроется с активированным venv!

### Создание нового проекта

1. Нажмите кнопку **"📁 Новый проект"**
2. Введите название проекта
3. Выберите директорию
4. Выберите версию Python
5. Нажмите **"✅ Создать"**
6. Терминал откроется с новым проектом и venv!

---

## ⌨️ Горячие клавиши

| Клавиша | Действие |
|---------|----------|
| **Двойной клик** | Открыть выбранное окружение |
| **Enter** | Открыть выбранное окружение |
| **F5** | Обновить список |
| **Ctrl+Q** | Выход |

---

## 🔧 Настройка

### Директории для поиска

Приложение автоматически сканирует **всю домашнюю директорию** (`~/`):

- Глубина поиска: **8 уровней**
- Исключаются системные директории:
  - `.git`, `.svn`, `.hg` — системы контроля версий
  - `node_modules`, `__pycache__`, `.cache` — кэш и зависимости
  - `.npm`, `.yarn`, `.pip` — менеджеры пакетов
  - `venv`, `.venv`, `env`, `.env` — виртуальные окружения
  - `dist`, `build`, `.eggs` — сборка Python
  - `.tox`, `.nox` — тестирование
  - `.idea`, `.vscode` — IDE
  - `vendor`, `bundle` — Ruby/PHP зависимости

### Добавление пользовательских директорий

1. Нажмите **"📁 Указать путь"**
2. Выберите директорию
3. Список автоматически обновится

---

## 📁 Структура проекта

```
venv-launcher/
├── venv-launcher.py      # Основное приложение
├── venv-launcher.desktop # Файл для меню приложений
├── README.md             # Документация
├── LICENSE               # Лицензия
├── .gitignore            # Git ignore
├── install.sh            # Скрипт установки
├── uninstall.sh          # Скрипт удаления
└── screenshots/          # Скриншоты
    ├── main.png
    └── new-project.png
```

---

## 🛠️ Требования

- **Python 3.8+**
- **tkinter** (обычно установлен по умолчанию)
- **Linux** (gnome-terminal, konsole, xfce4-terminal, xterm, alacritty)

### Установка зависимостей

```bash
# Debian/Ubuntu
sudo apt install python3-tk

# Fedora
sudo dnf install python3-tkinter

# Arch
sudo pacman -S tk
```

---

## 📝 Лицензия

MIT License — см. файл [LICENSE](LICENSE)

---

## 🤝 Вклад

Pull Request приветствуются!

---

## 📧 Контакты

Автор: ZDarow
