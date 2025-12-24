#!/bin/bash

# Cores
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}=== VERIFICAÇÃO DE ANONIMATO (VPN + TOR) ===${NC}"
echo ""

# 1. VERIFICAR VPN (Interface tun0)
echo -e "${YELLOW}1. Verificando interface VPN (tun0)...${NC}"
if ip addr show tun0 > /dev/null 2>&1; then
    echo -e "${GREEN}✅ Interface tun0 encontrada (VPN ativa no sistema)${NC}"
else
    echo -e "${RED}❌ Interface tun0 NÃO encontrada (VPN desligada?)${NC}"
fi

# 2. VERIFICAR IP PÚBLICO (VPN)
echo ""
echo -e "${YELLOW}2. Verificando seu IP Público atual...${NC}"
CURRENT_IP=$(curl -s https://ifconfig.me --max-time 5)
if [ -z "$CURRENT_IP" ]; then
    echo -e "${RED}❌ Não foi possível obter IP público (sem internet?)${NC}"
else
    echo -e "Seu IP atual é: ${GREEN}$CURRENT_IP${NC}"
    echo -e "${BLUE}DICA: Verifique se este IP é do seu provedor ou da VPN.${NC}"
fi

# 3. VERIFICAR SERVIÇO TOR
echo ""
echo -e "${YELLOW}3. Verificando serviço Tor...${NC}"
if systemctl is-active --quiet tor; then
    echo -e "${GREEN}✅ Serviço Tor está RODANDO${NC}"
else
    echo -e "${RED}❌ Serviço Tor está PARADO${NC}"
fi

# 4. VERIFICAR CONEXÃO VIA TOR
echo ""
echo -e "${YELLOW}4. Testando conexão via Tor (Socks5)...${NC}"
TOR_IP=$(curl --socks5 127.0.0.1:9050 -s https://check.torproject.org/api/ip --max-time 10)

if [[ "$TOR_IP" == *"IP"* ]]; then
    echo -e "${GREEN}✅ Conexão via Tor funcionando!${NC}"
    echo -e "IP do Tor: $TOR_IP"
else
    echo -e "${RED}❌ Falha ao conectar via Tor (Proxy 127.0.0.1:9050)${NC}"
fi

echo ""
echo -e "${BLUE}=== FIM DA VERIFICAÇÃO ===${NC}"
