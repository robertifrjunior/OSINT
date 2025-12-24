#!/bin/bash

# Cores
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m'

echo -e "${BLUE}=== VERIFICAÇÃO DE ANONIMATO V2 ===${NC}"
echo ""

# 1. VERIFICAR IP PÚBLICO (VPN)
echo -e "${YELLOW}1. Verificando IP Público (VPN)...${NC}"
CURRENT_IP_INFO=$(curl -s ipinfo.io/json --max-time 10)
CURRENT_IP=$(echo "$CURRENT_IP_INFO" | grep '"ip"' | cut -d'"' -f4)
COUNTRY=$(echo "$CURRENT_IP_INFO" | grep '"country"' | cut -d'"' -f4)
ORG=$(echo "$CURRENT_IP_INFO" | grep '"org"' | cut -d'"' -f4)

if [ -z "$CURRENT_IP" ]; then
    echo -e "${RED}❌ Sem acesso à internet.${NC}"
else
    echo -e "Seu IP: ${GREEN}$CURRENT_IP${NC}"
    echo -e "País: ${GREEN}$COUNTRY${NC}"
    echo -e "Provedor: ${GREEN}$ORG${NC}"
    
    echo ""
    echo -e "${BLUE}ANÁLISE VPN:${NC}"
    if [[ "$COUNTRY" != "BR" ]]; then
        echo -e "${GREEN}✅ Você parece estar conectado a uma VPN (País diferente do Brasil).${NC}"
        echo -e "(Como você está em uma VM, a VPN provavelmente está rodando no Windows/Host)."
    else
        echo -e "${RED}⚠️ CUIDADO: Seu IP ainda é do Brasil. Se você não está no Brasil, ok. Se está, a VPN pode estar desligada.${NC}"
    fi
fi

# 2. VERIFICAR TOR
echo ""
echo -e "${YELLOW}2. Verificando Conexão Tor...${NC}"

# Verificar se a porta está aberta
if nc -z 127.0.0.1 9050 2>/dev/null; then
    echo -e "Porta 9050 aberta: ${GREEN}SIM${NC}"
    
    # Tentar conectar via Tor
    echo "Testando conexão..."
    TOR_CHECK=$(curl --socks5-hostname 127.0.0.1:9050 -s https://check.torproject.org/api/ip --max-time 15)
    
    if [[ "$TOR_CHECK" == *"IP"* ]]; then
        TOR_IP=$(echo "$TOR_CHECK" | grep '"IP"' | cut -d'"' -f4)
        echo -e "${GREEN}✅ CONECTADO AO TOR!${NC}"
        echo -e "Seu IP Tor: ${GREEN}$TOR_IP${NC}"
    else
        echo -e "${RED}❌ O serviço Tor está rodando, mas não consegui conectar à internet por ele.${NC}"
        echo "Tentando reiniciar o Tor..."
        sudo systemctl restart tor
        echo "Tente rodar este script novamente em 10 segundos."
    fi
else
    echo -e "${RED}❌ O serviço Tor não está ouvindo na porta 9050.${NC}"
    echo "Tentando iniciar..."
    sudo systemctl start tor
fi

echo ""
echo -e "${BLUE}=== FIM ===${NC}"
