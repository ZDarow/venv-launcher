#!/bin/bash
# ═══════════════════════════════════════════════════════════
# Venv Launcher - Удаление
# ═══════════════════════════════════════════════════════════

set -e

RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}╔══════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║   Python Venv Launcher - Удаление                       ║${NC}"
echo -e "${BLUE}╚══════════════════════════════════════════════════════════╝${NC}"
echo ""

INSTALL_DIR="$HOME/.local/opt/venv-launcher"
BIN_DIR="$HOME/.local/bin"

read -p "Вы уверены что хотите удалить Venv Launcher? (y/n): " -n 1 -r
echo ""

if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Удаление отменено"
    exit 0
fi

echo -e "${YELLOW}Удаление...${NC}"

# Удаление файлов
rm -rf "$INSTALL_DIR"
echo -e "  ${GREEN}✓${NC} Удалено: $INSTALL_DIR"

rm -f "$BIN_DIR/venv-launcher"
echo -e "  ${GREEN}✓${NC} Удалено: $BIN_DIR/venv-launcher"

rm -f "$HOME/.local/share/applications/venv-launcher.desktop"
echo -e "  ${GREEN}✓${NC} Удалено: $HOME/.local/share/applications/venv-launcher.desktop"

echo ""
echo -e "${GREEN}✓ Venv Launcher удалён${NC}"
