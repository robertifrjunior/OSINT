#!/bin/bash

######################################
# Script de Limpeza COMPLETA do INFOSEC
# Remove TODOS os resquícios encontrados
######################################

set -e

# Cores
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${GREEN}"
echo "╔═══════════════════════════════════════════════════╗"
echo "║   LIMPEZA COMPLETA - CENTRAL INFOSEC             ║"
echo "║   Removendo TODOS os resquícios                  ║"
echo "╚═══════════════════════════════════════════════════╝"
echo -e "${NC}"

# Função para log
log_info() {
    echo -e "${BLUE}[INFO]${NC} $1"
}

log_success() {
    echo -e "${GREEN}[✓]${NC} $1"
}

log_warning() {
    echo -e "${YELLOW}[!]${NC} $1"
}

log_error() {
    echo -e "${RED}[✗]${NC} $1"
}

# Verificar se NÃO é root
if [ "$EUID" -eq 0 ]; then 
    log_error "NÃO execute este script como root (não use sudo)"
    log_info "O script pedirá senha quando necessário"
    exit 1
fi

# Contar arquivos antes
log_info "Procurando resquícios do INFOSEC..."
total_before=$(locate -i infosec 2>/dev/null | wc -l)
echo -e "${YELLOW}Total de referências encontradas: $total_before${NC}"
echo ""

read -p "Deseja ver a lista completa antes de remover? (s/n): " show_list
if [[ "$show_list" == "s" ]] || [[ "$show_list" == "S" ]]; then
    locate -i infosec 2>/dev/null | head -30
    echo ""
fi

read -p "Continuar com a remoção? (s/n): " confirm
if [[ "$confirm" != "s" ]] && [[ "$confirm" != "S" ]]; then
    log_warning "Operação cancelada pelo usuário"
    exit 0
fi

echo ""
log_info "=== INICIANDO LIMPEZA ==="
echo ""

# 1. REMOVER DIRETÓRIO PRINCIPAL DO TEMA (/opt/Central-InfoSec)
log_info "1. Removendo diretório principal do tema..."
if [ -d "/opt/Central-InfoSec" ]; then
    sudo rm -rf /opt/Central-InfoSec
    log_success "Diretório /opt/Central-InfoSec removido"
else
    log_info "Diretório /opt/Central-InfoSec não existe"
fi

# 2. LIMPAR CACHE DO ZSH (arquivos com hostname antigo)
log_info "2. Limpando cache do ZSH..."
rm -f ~/.zcompdump-Central-InfoSec* 2>/dev/null
rm -f ~/.zsh_history-Central-InfoSec* 2>/dev/null
log_success "Cache do ZSH limpo"

# 3. LIMPAR CACHE DE SESSÕES
log_info "3. Limpando cache de sessões..."
rm -rf ~/.cache/sessions/*Central-InfoSec* 2>/dev/null
log_success "Cache de sessões limpo"

# 4. LIMPAR CACHE JAVA
log_info "4. Limpando cache Java..."
find ~/.java -name "*Central-InfoSec*" -delete 2>/dev/null
log_success "Cache Java limpo"

# 5. LIMPAR DADOS DO FIREFOX
log_info "5. Limpando dados do Firefox..."
if [ -d ~/.mozilla/firefox ]; then
    find ~/.mozilla/firefox -path "*centralinfosec.com*" -delete 2>/dev/null
    find ~/.mozilla/firefox -path "*centralinfosec*" -delete 2>/dev/null
    log_success "Dados do Firefox limpos"
else
    log_info "Diretório do Firefox não encontrado"
fi

# 6. LIMPAR OUTROS CACHES
log_info "6. Limpando outros caches..."
rm -rf ~/.cache/*infosec* 2>/dev/null
rm -rf ~/.local/share/*infosec* 2>/dev/null
rm -rf ~/.*infosec* 2>/dev/null
log_success "Outros caches limpos"

# 7. PROCURAR E REMOVER ARQUIVOS EM /usr/share E /etc
log_info "7. Procurando em diretórios do sistema..."
sudo find /usr/share -iname "*infosec*" -delete 2>/dev/null
sudo find /etc -iname "*infosec*" -delete 2>/dev/null
log_success "Diretórios do sistema limpos"

# 8. ATUALIZAR DATABASE DO LOCATE
log_info "8. Atualizando database do locate..."
sudo updatedb 2>/dev/null &
log_success "Database do locate sendo atualizada em background"

# 9. LIMPAR HISTÓRICO DO ZSH/BASH (remover comandos com infosec)
log_info "9. Limpando histórico de comandos..."
if [ -f ~/.zsh_history ]; then
    sed -i '/[Ii]nfo[Ss]ec/d' ~/.zsh_history 2>/dev/null
    log_success "Histórico do ZSH limpo"
fi

if [ -f ~/.bash_history ]; then
    sed -i '/[Ii]nfo[Ss]ec/d' ~/.bash_history 2>/dev/null
    log_success "Histórico do Bash limpo"
fi

# 10. REGENERAR CACHE DO ZSH
log_info "10. Regenerando cache do ZSH..."
rm -f ~/.zcompdump* 2>/dev/null
if command -v zsh &> /dev/null; then
    zsh -c "autoload -U compinit && compinit" 2>/dev/null || true
    log_success "Cache do ZSH regenerado"
fi

echo ""
log_info "=== LIMPEZA CONCLUÍDA ==="
echo ""

# Aguardar updatedb terminar
log_info "Aguardando atualização do database do locate (5 segundos)..."
sleep 5

# Verificar novamente
log_info "Verificando resquícios restantes..."
total_after=$(locate -i infosec 2>/dev/null | wc -l)

echo ""
echo -e "${GREEN}════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}            RESULTADO DA LIMPEZA${NC}"
echo -e "${GREEN}════════════════════════════════════════════════════${NC}"
echo ""
echo -e "${BLUE}Referências antes:${NC} $total_before"
echo -e "${BLUE}Referências depois:${NC} $total_after"
echo -e "${BLUE}Removidos:${NC} $((total_before - total_after))"
echo ""

if [ $total_after -eq 0 ]; then
    echo -e "${GREEN}🎉 PERFEITO! Nenhum resquício do INFOSEC encontrado!${NC}"
elif [ $total_after -lt 5 ]; then
    echo -e "${YELLOW}⚠ Ainda existem $total_after referências (provavelmente em logs):${NC}"
    locate -i infosec 2>/dev/null
    echo ""
    echo -e "${YELLOW}Esses arquivos são geralmente logs antigos e podem ser ignorados.${NC}"
else
    echo -e "${YELLOW}⚠ Ainda existem $total_after referências:${NC}"
    locate -i infosec 2>/dev/null | head -20
    echo ""
    echo -e "${YELLOW}Execute novamente ou remova manualmente.${NC}"
fi

echo ""
echo -e "${GREEN}════════════════════════════════════════════════════${NC}"
echo ""

# Verificar hostname
current_hostname=$(hostname)
if [[ "$current_hostname" == *"InfoSec"* ]] || [[ "$current_hostname" == *"infosec"* ]]; then
    echo -e "${YELLOW}❗ ATENÇÃO: Seu hostname ainda é '$current_hostname'${NC}"
    echo ""
    read -p "Deseja alterar o hostname para 'kali-hacker'? (s/n): " change_hostname
    
    if [[ "$change_hostname" == "s" ]] || [[ "$change_hostname" == "S" ]]; then
        sudo hostnamectl set-hostname kali-hacker
        sudo sed -i "s/$current_hostname/kali-hacker/g" /etc/hosts
        log_success "Hostname alterado para kali-hacker"
        log_warning "Feche e abra um novo terminal para ver a mudança"
    fi
else
    log_success "Hostname está correto: $current_hostname"
fi

echo ""
echo -e "${BLUE}PRÓXIMOS PASSOS:${NC}"
echo ""
echo "1. Feche e abra um novo terminal"
echo "2. Execute: ${BLUE}source ~/.zshrc${NC} (se usar ZSH)"
echo "3. Verifique novamente: ${BLUE}locate -i infosec${NC}"
echo ""
echo -e "${GREEN}Limpeza completa finalizada!${NC}"
