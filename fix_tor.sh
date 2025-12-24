#!/bin/bash

# Cores
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}=== CORREÇÃO DE CONEXÃO TOR ===${NC}"

# 1. Corrigir Horário (Crítico para o Tor)
echo ""
echo -e "${YELLOW}1. Sincronizando relógio do sistema...${NC}"
echo "(O Tor não funciona se o relógio estiver errado)"
sudo date -s "$(wget -qSO- --max-redirect=0 google.com 2>&1 | grep Date: | cut -d' ' -f5-8)Z"
echo -e "${GREEN}Horário atual: $(date)${NC}"

# 2. Reiniciar Tor
echo ""
echo -e "${YELLOW}2. Reiniciando serviço Tor...${NC}"
sudo systemctl restart tor
echo "Aguardando 15 segundos para o Tor conectar (Bootstrap)..."
sleep 15

# 3. Verificar Logs de Bootstrap
echo ""
echo -e "${YELLOW}3. Verificando status da conexão...${NC}"
if sudo journalctl -u tor -n 20 | grep -q "Bootstrapped 100%"; then
    echo -e "${GREEN}✅ Tor conectou com sucesso (Bootstrapped 100%)!${NC}"
else
    echo -e "${YELLOW}⚠️ O Tor ainda está conectando ou teve erro. Últimos logs:${NC}"
    sudo journalctl -u tor -n 5 --no-pager
fi

# 4. Teste Final
echo ""
echo -e "${YELLOW}4. Testando acesso à internet via Tor...${NC}"
TOR_IP=$(curl --socks5-hostname 127.0.0.1:9050 -s https://check.torproject.org/api/ip --max-time 15)

if [[ "$TOR_IP" == *"IP"* ]]; then
    IP_ONLY=$(echo "$TOR_IP" | grep '"IP"' | cut -d'"' -f4)
    echo -e "${GREEN}🎉 SUCESSO! Você está navegando via Tor.${NC}"
    echo -e "Seu IP Tor: ${GREEN}$IP_ONLY${NC}"
else
    echo -e "${RED}❌ Falha no teste de conexão.${NC}"
    echo "Dica: Se sua VPN for muito restritiva, ela pode estar bloqueando o Tor."
fi
