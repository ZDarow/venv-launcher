# 🐍 Python Venv Launcher

**Быстрый запуск виртуальных Python окружений**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux-orange.svg)](https://linux.org)

---

## 📖 Описание

**Venv Launcher** — это GUI приложение для быстрого управления виртуальными окружениями Python.

### Возможности:

- ✅ **Автоматическое обнаружение** venv в проектах
- ✅ **Быстрый запуск** терминала с активированным venv
- ✅ **Создание новых проектов** с venv в один клик
- ✅ **Поиск и сканирование** пользовательских директорий
- ✅ **Тёмная тема** для комфортной работы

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

### Стандартные директории для поиска

Приложение автоматически сканирует:

- `~/projects`
- `~/dev`
- `~/workspace`
- `~/code`

### Добавление пользовательских директорий

1. Нажмите **"📁 Указать путь"** (в разработке)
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
└── screenshots/          # Скриншоты
    ├── main.png
    └── new-project.png
```

---

## 🛠️ Требования

- **Python 3.8+**
- **tkinter** (обычно установлен по умолчанию)
- **Linux** (GNOME, KDE, XFCE)
- **Терминал** (gnome-terminal, konsole, xfce4-terminal)

### Проверка зависимостей

```bash
# Проверка Python
python3 --version

# Проверка tkinter
python3 -c "import tkinter; print('OK')"

# Проверка терминала
which gnome-terminal  # или konsole, xfce4-terminal
```

---

## 🎯 Как это работает

### Активация окружения

При двойном клике на окружении:

1. Определяется путь к `activate` скрипту
2. Открывается терминал в рабочей директории
3. Выполняется `source activate`
4. Устанавливается PS1 с префиксом venv
5. Запускается интерактивная оболочка

### Создание проекта

1. Создаётся директория проекта
2. Выполняется `python3 -m venv venv`
3. Открывается терминал с активированным venv

---

## 🐛 Устранение проблем

### Терминал не открывается

```bash
# Проверьте доступные терминалы
which gnome-terminal
which konsole
which xfce4-terminal

# Установите если нет
sudo apt install gnome-terminal  # или konsole, xfce4-terminal
```

### Ошибка создания venv

```bash
# Установите python3-venv
sudo apt install python3-venv

# Проверьте версию Python
python3 --version
```

### Ошибка tkinter

```bash
# Установите tkinter
sudo apt install python3-tk
```

---

## 📝 Лицензия

MIT License - см. файл [LICENSE](LICENSE)

---

## 🤝 Вклад

Pull requests приветствуются! Для основных изменений, пожалуйста, откройте issue сначала.

---

## 📧 Контакты

- **GitHub Issues**: [Сообщить о проблеме](https://github.com/ZDarow/venv-launcher/issues)
- **Email**: oleg-mordovkin@yandex.ru

---

## 🙏 Благодарности

- [Python](https://python.org) - Язык программирования
- [Tkinter](https://docs.python.org/3/library/tkinter.html) - GUI библиотека
- [Linux Mint](https://linuxmint.com) - Тестовая платформа

---

## 📊 Статистика

![GitHub stars](https://img.shields.io/github/stars/ZDarow/venv-launcher?style=social)
![GitHub forks](https://img.shields.io/github/forks/ZDarow/venv-launcher?style=social)
![GitHub issues](https://img.shields.io/github/issues/ZDarow/venv-launcher)

---

**Сделано с ❤️ для Python разработчиков**
