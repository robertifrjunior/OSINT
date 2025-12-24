#!/bin/bash

echo "=========================================="
echo "   RESTAURAR BARRA DE TAREFAS DO KALI"
echo "=========================================="

# 1. Fechar o painel atual
echo "🛑 Parando o painel atual..."
xfce4-panel --quit
pkill xfconfd

# 2. Fazer backup (segurança)
echo "💾 Criando backup da configuração atual..."
BACKUP_DIR=~/backup_panel_$(date +%Y%m%d_%H%M%S)
mkdir -p "$BACKUP_DIR"
cp -r ~/.config/xfce4/panel "$BACKUP_DIR/" 2>/dev/null
cp ~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml "$BACKUP_DIR/" 2>/dev/null

# 3. Limpar configuração do usuário (Remove o InfoSec)
echo "🧹 Removendo configurações personalizadas..."
rm -rf ~/.config/xfce4/panel
rm -f ~/.config/xfce4/xfconf/xfce-perchannel-xml/xfce4-panel.xml

# 4. Restaurar padrão do sistema (Kali)
echo "dragon-icon" > ~/.config/xfce4/panel/whiskermenu-1.rc 2>/dev/null

# 5. Reiniciar o painel
echo "🚀 Iniciando novo painel padrão..."
# Inicia em background e desconecta do terminal
nohup xfce4-panel > /dev/null 2>&1 &

echo ""
echo "✅ Concluído!"
echo "A barra deve ter voltado ao padrão do Kali (Logo azul + Janelas)."
echo "Se a barra não apareceu, pressione Alt+F2 e digite: xfce4-panel"
