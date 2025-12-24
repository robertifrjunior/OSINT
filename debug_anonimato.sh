#!/bin/bash

# Cores
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}=== DEBUG ANONIMATO ===${NC}"

# 1. Checar interfaces de rede (para achar a VPN)
echo ""
echo -e "${YELLOW}1. Interfaces de Rede Ativas:${NC}"
ip -br addr show | grep -v "lo"

# 2. Checar portas do Tor
echo ""
echo -e "${YELLOW}2. Verificando onde o Tor está ouvindo:${NC}"
sudo netstat -tulpn | grep tor

# 3. Checar status detalhado do Tor
echo ""
echo -e "${YELLOW}3. Status do serviço Tor:${NC}"
systemctl status tor --no-pager | head -n 10

# 4. Checar IP Público (Info detalhada)
echo ""
echo -e "${YELLOW}4. Detalhes do IP Público:${NC}"
curl -s ipinfo.io/json | grep -E "ip|org|country"

echo ""
echo -e "${BLUE}=== FIM DO DEBUG ===${NC}"
