#!/bin/bash
# ═══════════════════════════════════════════════════════════
# Venv Launcher - Установка
# ═══════════════════════════════════════════════════════════

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   Python Venv Launcher - Установка                      ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
echo ""

# Проверка зависимостей
echo -e "${YELLOW}[1/4] Проверка зависимостей...${NC}"

# Python
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version)
    echo -e "  ${GREEN}✓${NC} $PYTHON_VERSION"
else
    echo -e "  ${RED}✗${NC} Python3 не найден"
    echo "Установите: sudo apt install python3"
    exit 1
fi

# Tkinter
if python3 -c "import tkinter" &> /dev/null; then
    echo -e "  ${GREEN}✓${NC} Tkinter доступен"
else
    echo -e "  ${RED}✗${NC} Tkinter не найден"
    echo "Установите: sudo apt install python3-tk"
    exit 1
fi

# Терминал
TERMINAL=""
for term in gnome-terminal konsole xfce4-terminal; do
    if command -v $term &> /dev/null; then
        TERMINAL=$term
        echo -e "  ${GREEN}✓${NC} $term найден"
        break
    fi
done

if [ -z "$TERMINAL" ]; then
    echo -e "  ${YELLOW}⚠${NC} Терминал не найден (gnome-terminal, konsole, xfce4-terminal)"
fi

echo ""

# Установка скрипта
echo -e "${YELLOW}[2/4] Установка скрипта...${NC}"

INSTALL_DIR="$HOME/.local/opt/venv-launcher"
BIN_DIR="$HOME/.local/bin"

mkdir -p "$INSTALL_DIR"
mkdir -p "$BIN_DIR"

cp venv-launcher.py "$INSTALL_DIR/"
chmod +x "$INSTALL_DIR/venv-launcher.py"

echo -e "  ${GREEN}✓${NC} Скрипт установлен в $INSTALL_DIR"

# Создание симлинка
echo -e "${YELLOW}[3/4] Создание симлинка...${NC}"

ln -sf "$INSTALL_DIR/venv-launcher.py" "$BIN_DIR/venv-launcher"
chmod +x "$BIN_DIR/venv-launcher"

echo -e "  ${GREEN}✓${NC} Символическая ссылка создана в $BIN_DIR"

# Установка .desktop файла
echo -e "${YELLOW}[4/4] Установка .desktop файла...${NC}"

mkdir -p "$HOME/.local/share/applications"

# Обновляем путь в .desktop файле
sed "s|Exec=.*|Exec=python3 $INSTALL_DIR/venv-launcher.py|" venv-launcher.desktop > "$HOME/.local/share/applications/venv-launcher.desktop"
chmod +x "$HOME/.local/share/applications/venv-launcher.desktop"

echo -e "  ${GREEN}✓${NC} .desktop файл установлен"

# Проверка PATH
if [[ ":$PATH:" != *":$HOME/.local/bin:"* ]]; then
    echo ""
    echo -e "${YELLOW}⚠️  Директория $HOME/.local/bin не в PATH${NC}"
    echo "Добавьте в ~/.bashrc:"
    echo '  export PATH="$HOME/.local/bin:$PATH"'
fi

echo ""
echo -e "${GREEN}═══════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}  УСТАНОВКА ЗАВЕРШЕНА${NC}"
echo -e "${GREEN}═══════════════════════════════════════════════════════════${NC}"
echo ""
echo "Запуск:"
echo "  • Из терминала: venv-launcher"
echo "  • Из меню приложений: 🐍 Python Venv Launcher"
echo ""
echo "Для удаления:"
echo "  rm -rf $INSTALL_DIR"
echo "  rm -f $BIN_DIR/venv-launcher"
echo "  rm -f $HOME/.local/share/applications/venv-launcher.desktop"
echo ""
