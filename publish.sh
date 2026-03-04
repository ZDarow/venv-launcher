#!/bin/bash
# ═══════════════════════════════════════════════════════════
# Быстрая публикация на GitHub
# ═══════════════════════════════════════════════════════════

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   Venv Launcher - Публикация на GitHub                  ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
echo ""

# Проверка Git
if ! command -v git &> /dev/null; then
    echo -e "${RED}✗ Git не установлен${NC}"
    echo "Установите: sudo apt install git"
    exit 1
fi
echo -e "${GREEN}✓${NC} Git найден"

# Настройка Git (если не настроен)
if [ -z "$(git config user.name)" ]; then
    echo ""
    echo -e "${YELLOW}Настройка Git...${NC}"
    git config --global user.name "ZDarow"
    git config --global user.email "oleg-mordovkin@yandex.ru"
    echo -e "${GREEN}✓${NC} Git настроен"
fi

# Инициализация репозитория
echo ""
echo -e "${YELLOW}Инициализация репозитория...${NC}"

if [ ! -d ".git" ]; then
    git init
    echo -e "${GREEN}✓${NC} Git репозиторий создан"
else
    echo -e "${GREEN}✓${NC} Git репозиторий уже существует"
fi

# Добавление файлов
echo ""
echo -e "${YELLOW}Добавление файлов...${NC}"
git add .
echo -e "${GREEN}✓${NC} Файлы добавлены"

# Коммит
echo ""
echo -e "${YELLOW}Создание коммита...${NC}"
git commit -m "Initial commit: Python Venv Launcher v1.0.0"
echo -e "${GREEN}✓${NC} Коммит создан"

# Переименование ветки
git branch -M main
echo -e "${GREEN}✓${NC} Ветка переименована в main"

echo ""
echo -e "${GREEN}═══════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}  ЛОКАЛЬНАЯ ЧАСТЬ ЗАВЕРШЕНА${NC}"
echo -e "${GREEN}═══════════════════════════════════════════════════════════${NC}"
echo ""
echo "📝 СЛЕДУЮЩИЕ ШАГИ:"
echo ""
echo "1. Создайте репозиторий на GitHub:"
echo "   https://github.com/new"
echo ""
echo "   • Repository name: venv-launcher"
echo "   • Description: Быстрый запуск виртуальных Python окружений"
echo "   • Public"
echo "   • НЕ создавайте с README (у нас уже есть)"
echo ""
echo "2. Выполните команды:"
echo ""
echo "   git remote add origin https://github.com/ZDarow/venv-launcher.git"
echo "   git push -u origin main"
echo ""
echo "3. Готово! Проект опубликован 🎉"
echo ""
