# 🔒 Manual Completo: VPN + Tor + Whonix - Anonimato Máximo

## 📋 Índice
1. [Visão Geral](#visão-geral)
2. [Arquitetura do Sistema](#arquitetura-do-sistema)
3. [Configuração Inicial](#configuração-inicial)
4. [Uso Diário](#uso-diário)
5. [Verificação de Segurança](#verificação-de-segurança)
6. [Troubleshooting](#troubleshooting)
7. [Comandos de Referência Rápida](#comandos-de-referência-rápida)

---

## 🎯 Visão Geral

Este manual documenta a configuração de um ambiente de pentest com **máximo anonimato** usando três camadas de proteção:

```
Você → VPN (ProtonVPN) → Tor (Whonix Gateway) → Internet
```

**Níveis de Proteção:**
- 🔵 **VPN**: Esconde seu IP real do Tor
- 🟣 **Tor**: Esconde suas atividades da VPN
- 🔴 **Whonix**: Isola tudo em máquina virtual

---

## 🏗️ Arquitetura do Sistema

### Componentes

1. **Kali Linux (VM Principal)**
   - Sistema operacional de pentest
   - IP: 10.152.152.11/24
   - Gateway: 10.152.152.10
   - DNS: 10.152.152.10

2. **Whonix Gateway (VM)**
   - Gateway Tor
   - IP Interno: 10.152.152.10
   - Porta SOCKS5: 9050

3. **ProtonVPN**
   - VPN gratuita
   - Protocolo: OpenVPN (UDP/TCP)
   - Servidores: Free tier

### Fluxo de Dados

```
┌─────────────┐     ┌─────────────┐     ┌─────────────┐     ┌──────────┐
│   Kali VM   │────▶│ ProtonVPN   │────▶│   Whonix    │────▶│ Internet │
│ 10.152.152  │     │ (VPN IP)    │     │   Gateway   │     │          │
│    .11      │     │             │     │  (Tor IP)   │     │          │
└─────────────┘     └─────────────┘     └─────────────┘     └──────────┘
```

---

## ⚙️ Configuração Inicial

### 1. Configurar Rede do Kali

#### VirtualBox - Configurações da VM Kali
```
Adaptador 1: Rede Interna
Nome: Whonix
```

#### Configuração de Rede no Kali

**Via GUI:**
1. Abra Configurações → Rede
2. Selecione "Wired connection 1"
3. Configure:
   - Method: **Manual**
   - Address: `10.152.152.11`
   - Netmask: `24` (ou 255.255.255.0)
   - Gateway: `10.152.152.10`
   - DNS: `10.152.152.10`

**Via Terminal:**
```bash
sudo nmcli con mod "Wired connection 1" ipv4.method manual
sudo nmcli con mod "Wired connection 1" ipv4.addresses 10.152.152.11/24
sudo nmcli con mod "Wired connection 1" ipv4.gateway 10.152.152.10
sudo nmcli con mod "Wired connection 1" ipv4.dns 10.152.152.10
sudo nmcli con up "Wired connection 1"
```

**Verificar:**
```bash
ip addr show eth0
# Deve mostrar: inet 10.152.152.11/24

ip route show
# Deve mostrar: default via 10.152.152.10

cat /etc/resolv.conf
# Deve mostrar: nameserver 10.152.152.10
```

---

### 2. Configurar Whonix Gateway

#### VirtualBox - Configurações da VM Whonix Gateway
```
Adaptador 1: NAT (para internet)
Adaptador 2: Rede Interna, Nome: Whonix
```

#### Iniciar Whonix Gateway
```bash
# Inicie a VM Whonix Gateway
# Aguarde 1-2 minutos para o Tor inicializar completamente
```

#### Verificar Whonix (dentro da VM Whonix Gateway)
```bash
# Verificar serviço Tor
sudo systemctl status tor
# Deve mostrar: active (running)

# Verificar interfaces de rede
ip addr show
# eth0: 10.0.2.x (NAT)
# eth1: 10.152.152.10 (Rede Interna)

# Verificar porta SOCKS
sudo ss -tlnp | grep 9050
# Deve mostrar: 10.152.152.10:9050
```

---

### 3. Configurar Proxychains no Kali

```bash
# 1. Instalar proxychains
sudo apt install -y proxychains4

# 2. Configurar
sudo nano /etc/proxychains4.conf

# 3. Procure a seção [ProxyList] e configure:
[ProxyList]
# Comente qualquer linha com 127.0.0.1
#socks5 127.0.0.1 9050

# Adicione:
socks5 10.152.152.10 9050

# 4. Salve: Ctrl+O, Enter, Ctrl+X
```

**Testar Proxychains:**
```bash
# Teste básico
proxychains4 curl https://api.ipify.org

# Deve mostrar um IP do Tor (não seu IP real)
```

---

### 4. Instalar e Configurar ProtonVPN

#### Criar Conta ProtonVPN
1. Acesse: https://protonvpn.com/free-vpn
2. Crie uma conta gratuita
3. Confirme o email

#### Baixar Configurações OpenVPN
1. Login: https://account.protonvpn.com/login
2. Downloads: https://account.protonvpn.com/downloads
3. Selecione:
   - Platform: **Linux**
   - Protocol: **UDP** (ou TCP se UDP não funcionar)
   - **Free servers**: Baixe os arquivos .ovpn

#### Organizar Arquivos
```bash
# Criar diretório
mkdir -p ~/vpn-configs

# Mover arquivos baixados
mv ~/Downloads/*.ovpn ~/vpn-configs/

# Listar arquivos disponíveis
ls ~/vpn-configs/
```

#### Instalar OpenVPN
```bash
sudo apt update
sudo apt install -y openvpn
```

---

## 🚀 Uso Diário

### Ordem de Inicialização

**SEMPRE siga esta ordem:**

1. ✅ **Inicie Whonix Gateway** (aguarde 1-2 minutos)
2. ✅ **Inicie Kali VM**
3. ✅ **Conecte à VPN**
4. ✅ **Use proxychains para anonimato**

### Conectar à VPN

#### Método 1: Terminal (Recomendado)
```bash
# Listar servidores disponíveis
ls ~/vpn-configs/

# Conectar (exemplo: servidor holandês)
sudo openvpn --config ~/vpn-configs/nl-free-01.protonvpn.udp.ovpn

# Digite suas credenciais ProtonVPN quando solicitado
# Username: seu_email@protonvpn.com
# Password: sua_senha

# Aguarde a mensagem: "Initialization Sequence Completed"
```

#### Método 2: Background (Daemon)
```bash
# Rodar VPN em background
sudo openvpn --config ~/vpn-configs/nl-free-01.protonvpn.udp.ovpn --daemon

# Verificar se está rodando
ps aux | grep openvpn

# Parar VPN
sudo killall openvpn
```

#### Método 3: Script Interativo
```bash
# Criar script de conexão
cat > ~/vpn-connect.sh << 'EOF'
#!/bin/bash
echo "=== Servidores ProtonVPN Disponíveis ==="
ls ~/vpn-configs/*.ovpn | nl
echo ""
read -p "Escolha o número do servidor: " num
file=$(ls ~/vpn-configs/*.ovpn | sed -n "${num}p")
echo "Conectando a: $(basename $file)"
sudo openvpn --config "$file"
EOF

chmod +x ~/vpn-connect.sh

# Usar
~/vpn-connect.sh
```

### Verificar Conexões

```bash
# 1. Verificar IP sem proteção (NÃO USE PARA PENTEST!)
curl https://api.ipify.org
# Resultado: Seu IP real

# 2. Conectar à VPN e verificar
curl https://api.ipify.org
# Resultado: IP da VPN (ex: 185.220.100.255)

# 3. Usar Tor e verificar
proxychains4 curl https://api.ipify.org
# Resultado: IP do Tor (ex: 45.138.16.42)

# 4. Verificar se está usando Tor
proxychains4 curl https://check.torproject.org/api/ip
# Resultado: {"IsTor":true,"IP":"45.138.16.42"}
```

---

## 🔍 Verificação de Segurança

### Checklist de Segurança

Execute estes testes **ANTES** de qualquer atividade sensível:

```bash
# 1. Verificar configuração de rede do Kali
ip addr show eth0
# ✅ Deve mostrar: 10.152.152.11/24

# 2. Verificar gateway
ip route show
# ✅ Deve mostrar: default via 10.152.152.10

# 3. Verificar DNS
cat /etc/resolv.conf
# ✅ Deve mostrar: nameserver 10.152.152.10

# 4. Ping no gateway (vai falhar - NORMAL!)
ping -c 2 10.152.152.10
# ❌ 100% packet loss (Whonix bloqueia ICMP por segurança)

# 5. Testar porta Tor
nc -zv 10.152.152.10 9050
# ✅ Deve mostrar: open

# 6. Verificar VPN
curl https://api.ipify.org
# ✅ Deve mostrar IP da VPN (não seu IP real)

# 7. Verificar Tor
proxychains4 curl https://api.ipify.org
# ✅ Deve mostrar IP do Tor (diferente da VPN)

# 8. Confirmar anonimato
proxychains4 curl https://check.torproject.org/api/ip
# ✅ Deve retornar: {"IsTor":true}

# 9. Teste de DNS leak
proxychains4 curl https://www.dnsleaktest.com
# ✅ Não deve mostrar seu ISP real
```

### Script de Verificação Automática

```bash
# Criar script de verificação
cat > ~/check-anonymity.sh << 'EOF'
#!/bin/bash

echo "=== Verificação de Anonimato ==="
echo ""

echo "[1/5] Verificando configuração de rede..."
IP=$(ip addr show eth0 | grep "inet " | awk '{print $2}')
if [[ $IP == "10.152.152.11/24" ]]; then
    echo "✅ IP do Kali: $IP"
else
    echo "❌ IP incorreto: $IP"
fi

echo ""
echo "[2/5] Verificando gateway..."
GW=$(ip route | grep default | awk '{print $3}')
if [[ $GW == "10.152.152.10" ]]; then
    echo "✅ Gateway: $GW"
else
    echo "❌ Gateway incorreto: $GW"
fi

echo ""
echo "[3/5] Verificando VPN..."
VPN_IP=$(curl -s https://api.ipify.org)
echo "🔵 IP da VPN: $VPN_IP"

echo ""
echo "[4/5] Verificando Tor..."
TOR_IP=$(proxychains4 curl -s https://api.ipify.org 2>/dev/null)
echo "🟣 IP do Tor: $TOR_IP"

echo ""
echo "[5/5] Verificando anonimato..."
TOR_CHECK=$(proxychains4 curl -s https://check.torproject.org/api/ip 2>/dev/null | grep -o '"IsTor":true')
if [[ $TOR_CHECK == '"IsTor":true' ]]; then
    echo "✅ Tor confirmado!"
else
    echo "❌ Tor não detectado!"
fi

echo ""
echo "=== Resumo ==="
echo "VPN IP: $VPN_IP"
echo "Tor IP: $TOR_IP"
echo ""
EOF

chmod +x ~/check-anonymity.sh

# Usar
~/check-anonymity.sh
```

---

## 🛠️ Uso com Ferramentas de Pentest

### Nmap

```bash
# ❌ NÃO USE (não funciona com proxy):
proxychains4 nmap -sS target.com

# ✅ USE (TCP connect scan):
proxychains4 nmap -sT -Pn target.com

# Scan rápido de portas específicas
proxychains4 nmap -sT -Pn -p 80,443,22,21,3389 target.com

# Scan com detecção de versão
proxychains4 nmap -sT -Pn -p 80,443 -sV target.com

# Scan otimizado para Tor
proxychains4 nmap -sT -Pn --host-timeout 5m -T2 target.com
```

### Pentest Toolkit

```bash
# Executar o toolkit com anonimato
proxychains4 python3 pentest_toolkit_v2.py

# Ou criar alias
echo 'alias ptk="proxychains4 python3 ~/pentest_toolkit_v2.py"' >> ~/.zshrc
source ~/.zshrc

# Usar
ptk
```

### Outras Ferramentas

```bash
# SQLMap
proxychains4 sqlmap -u "http://target.com/page?id=1" --batch

# Gobuster
proxychains4 gobuster dir -u http://target.com -w /usr/share/wordlists/dirb/common.txt

# Metasploit
proxychains4 msfconsole

# Firefox
proxychains4 firefox

# Curl
proxychains4 curl https://target.com

# Wget
proxychains4 wget https://target.com/file.zip

# TheHarvester
proxychains4 theHarvester -d target.com -b all

# Sublist3r
proxychains4 sublist3r -d target.com
```

---

## 🎯 Comandos de Referência Rápida

### Atalhos Configurados

Adicione ao `~/.zshrc`:

```bash
# Atalhos VPN + Tor
alias vpnconnect='~/vpn-connect.sh'
alias vpnstop='sudo killall openvpn'
alias vpnstatus='ps aux | grep openvpn'

alias torcheck='proxychains4 curl https://check.torproject.org/api/ip'
alias torip='proxychains4 curl https://api.ipify.org'
alias vpnip='curl https://api.ipify.org'

alias checkall='~/check-anonymity.sh'

# Atalhos de ferramentas
alias torcurl='proxychains4 curl'
alias tornmap='proxychains4 nmap -sT -Pn'
alias torptk='proxychains4 python3 ~/pentest_toolkit_v2.py'
```

Depois:
```bash
source ~/.zshrc
```

### Comandos Essenciais

| Comando | Descrição |
|---------|-----------|
| `vpnconnect` | Conectar à VPN (interativo) |
| `vpnstop` | Desconectar VPN |
| `vpnstatus` | Ver status da VPN |
| `vpnip` | Ver IP da VPN |
| `torip` | Ver IP do Tor |
| `torcheck` | Verificar se está usando Tor |
| `checkall` | Verificação completa de anonimato |
| `torcurl URL` | Curl através do Tor |
| `tornmap TARGET` | Nmap através do Tor |
| `torptk` | Pentest Toolkit com Tor |

---

## 🔧 Troubleshooting

### Problema: Ping não funciona no gateway

**Sintoma:**
```bash
ping 10.152.152.10
# 100% packet loss
```

**Solução:**
✅ **Isso é NORMAL!** O Whonix bloqueia ICMP por segurança.

**Teste alternativo:**
```bash
nc -zv 10.152.152.10 9050
# Deve mostrar: open
```

---

### Problema: VPN não conecta (AUTH_FAILED)

**Sintoma:**
```
AUTH_FAILED
```

**Solução:**
1. Verifique suas credenciais ProtonVPN
2. Certifique-se de usar o email completo
3. Tente resetar a senha em: https://account.protonvpn.com

---

### Problema: Tor muito lento

**Sintoma:**
Nmap demora muito ou timeout

**Solução:**
```bash
# 1. Use scan otimizado
proxychains4 nmap -sT -Pn -T2 --host-timeout 5m target.com

# 2. Scan só portas importantes
proxychains4 nmap -sT -Pn -p 80,443,22 target.com

# 3. Use ferramentas mais rápidas
proxychains4 nc -zv target.com 80 443 22
```

---

### Problema: Proxychains não funciona

**Sintoma:**
```
[proxychains] Strict chain  ...  127.0.0.1:9050  ...  timeout
```

**Solução:**
```bash
# Verificar configuração
cat /etc/proxychains4.conf | grep -A 5 "\[ProxyList\]"

# Deve mostrar:
# socks5 10.152.152.10 9050

# Se estiver errado, corrigir:
sudo nano /etc/proxychains4.conf
# Comente: #socks5 127.0.0.1 9050
# Adicione: socks5 10.152.152.10 9050
```

---

### Problema: DNS Leak

**Sintoma:**
Sites mostram seu ISP real

**Solução:**
```bash
# Verificar DNS
cat /etc/resolv.conf
# Deve mostrar APENAS: nameserver 10.152.152.10

# Se tiver outros DNS, editar:
sudo nano /etc/resolv.conf
# Deixe apenas: nameserver 10.152.152.10

# Testar
proxychains4 curl https://www.dnsleaktest.com
```

---

### Problema: VPN desconecta

**Sintoma:**
VPN cai e volta ao IP real

**Solução - Kill Switch:**
```bash
# Bloquear internet se VPN cair
sudo iptables -A OUTPUT -o tun+ -j ACCEPT
sudo iptables -A OUTPUT -d 10.152.152.0/24 -j ACCEPT
sudo iptables -A OUTPUT -j DROP

# Salvar regras
sudo iptables-save > /etc/iptables/rules.v4

# Restaurar internet normal (quando quiser)
sudo iptables -F
```

---

### Problema: Whonix Gateway não responde

**Sintoma:**
```bash
nc -zv 10.152.152.10 9050
# Connection refused
```

**Solução:**
```bash
# No Whonix Gateway, verificar:
sudo systemctl status tor
# Se não estiver rodando:
sudo systemctl restart tor

# Verificar firewall:
sudo whonix_firewall

# Reiniciar Whonix Gateway completamente
```

---

## 📊 Comparação de Métodos

| Método | Velocidade | Anonimato | Custo | Uso |
|--------|-----------|-----------|-------|-----|
| **Direto** | ⚡⚡⚡⚡⚡ | ❌ | Grátis | Testes locais |
| **VPN** | ⚡⚡⚡⚡ | ⭐⭐⭐ | $0-10/mês | Bypass geo-block |
| **Tor** | ⚡⚡ | ⭐⭐⭐⭐⭐ | Grátis | Anonimato máximo |
| **VPN+Tor** | ⚡⚡⚡ | ⭐⭐⭐⭐⭐ | $0-10/mês | **Recomendado** |

---

## 🔒 Boas Práticas de Segurança

### DO ✅

- ✅ Sempre verifique anonimato antes de atividades sensíveis
- ✅ Use `proxychains4` para todas as ferramentas de rede
- ✅ Mantenha VPN e Tor sempre ativos durante pentest
- ✅ Use `-sT -Pn` com Nmap através do Tor
- ✅ Reinicie circuito Tor periodicamente
- ✅ Verifique DNS leak regularmente
- ✅ Use HTTPS sempre que possível

### DON'T ❌

- ❌ Não use torrents através do Tor
- ❌ Não faça login em contas pessoais quando anônimo
- ❌ Não use `-sS` (SYN scan) com proxychains
- ❌ Não confie apenas na VPN para anonimato
- ❌ Não desabilite o firewall do Whonix
- ❌ Não use ping para testar conectividade com Whonix
- ❌ Não execute ferramentas sem proxychains

---

## 📚 Recursos Adicionais

### Documentação Oficial

- **Whonix**: https://www.whonix.org/wiki/Documentation
- **Tor Project**: https://www.torproject.org/docs/
- **ProtonVPN**: https://protonvpn.com/support/
- **Proxychains**: https://github.com/haad/proxychains

### Ferramentas de Verificação

- **Check Tor**: https://check.torproject.org
- **DNS Leak Test**: https://www.dnsleaktest.com
- **IP Check**: https://api.ipify.org
- **Browser Leak Test**: https://browserleaks.com

### Comunidades

- **Whonix Forum**: https://forums.whonix.org
- **Kali Forums**: https://forums.kali.org
- **r/Whonix**: https://reddit.com/r/Whonix
- **r/TOR**: https://reddit.com/r/TOR

---

## ⚠️ Aviso Legal

**IMPORTANTE:**

- Este manual é para fins **educacionais** e **testes autorizados** apenas
- Uso não autorizado de ferramentas de pentest é **ILEGAL**
- Sempre obtenha **permissão por escrito** antes de testar sistemas
- O autor não se responsabiliza por uso indevido destas informações
- Siga as leis locais e regulamentações aplicáveis
- Pratique **responsible disclosure** ao encontrar vulnerabilidades

---

## 📝 Changelog

### Versão 1.0 (2025-12-02)
- ✅ Configuração inicial Kali + Whonix
- ✅ Integração ProtonVPN
- ✅ Configuração Proxychains
- ✅ Scripts de verificação
- ✅ Guia de troubleshooting
- ✅ Comandos de referência rápida

---

**Criado por:** Rick  
**Data:** 02/12/2025  
**Versão:** 1.0  
**Status:** ✅ Testado e Funcionando

---

**🛡️ Stay Anonymous, Stay Safe! 🔒**
