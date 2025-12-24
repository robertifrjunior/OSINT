# 📋 Histórico Completo - Configuração do Laboratório Security Onion

**Data:** 09/12/2025  
**Objetivo:** Configurar rede entre Kali Linux, Metasploitable 2 e Security Onion para laboratório de Blue Team

---

## 🎯 Problema Inicial

O Kali não conseguia pingar o Metasploitable devido ao Whonix bloqueando o tráfego local.

---

## 🔧 Soluções Implementadas

### 1. Problema: Whonix Bloqueando Tráfego Local

**Sintoma:** Kali não conseguia pingar Metasploitable (`10.152.152.20`)

**Tentativas:**
- Adicionar rota específica: `sudo ip route add 10.152.152.0/24 dev eth1 src 10.152.152.1` → **Erro: Invalid prefsrc address**
- Desabilitar eth0 temporariamente

**Causa:** IP `10.152.152.1` não estava configurado na `eth1`

---

### 2. Mudança para Rede NAT

**Decisão:** Migrar de Rede Interna "labnet" para Rede NAT "LabNetwork"

**Configuração VirtualBox:**

#### Kali Linux:
- Adaptador 1: Rede NAT → LabNetwork
- Modo Promíscuo: Recusar

#### Metasploitable 2:
- Adaptador 1: Rede NAT → LabNetwork
- Modo Promíscuo: Recusar

#### Security Onion:
- Adaptador 1: Rede NAT → LabNetwork
- Adaptador 2: Rede NAT → LabNetwork + Modo Promíscuo: Permitir Tudo

---

### 3. Configuração de IPs

#### Kali:
```bash
# Remover IP antigo
sudo ip addr del 10.152.152.11/24 dev eth0

# Obter IP via DHCP
sudo dhclient eth0

# IP obtido: 10.0.2.15 (conflito com Security Onion)
# Mudança para: 10.0.2.19
sudo ip addr del 10.0.2.15/24 dev eth0
sudo ip addr add 10.0.2.19/24 dev eth0
```

**IP Final:** `10.0.2.19`

#### Metasploitable 2:
```bash
# Configurar IP estático
sudo ifconfig eth0 10.0.2.20 netmask 255.255.255.0 up

# Desabilitar firewall
sudo iptables -F
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT

# Iniciar serviços
sudo /etc/init.d/apache2 restart
sudo /etc/init.d/mysql restart
sudo /etc/init.d/vsftpd restart
sudo /etc/init.d/ssh restart
```

**IP Final:** `10.0.2.20`

#### Security Onion:
```bash
# Ativar interface
sudo ip link set enp0s3 up

# Adicionar IP na Rede NAT
sudo ip addr add 10.0.2.15/24 dev enp0s3

# Adicionar rota padrão
sudo ip route add default via 10.0.2.1 dev enp0s3

# Reconfigurar serviços
sudo salt-call state.highstate
```

**IPs Finais:**
- `10.152.152.9/24` (IP antigo - ainda presente)
- `10.0.2.15/24` (IP novo - Rede NAT)

---

### 4. Problemas com Serviços do Security Onion

**Sintoma:** Ping funcionava, mas porta 443 não respondia

**Diagnóstico:**
```bash
sudo netstat -tlnp | grep 443
# Porta 443 escutando apenas em IPs específicos, não em 10.0.2.15
```

**Solução:**
```bash
# Reiniciar containers web
sudo docker restart so-nginx so-soc so-kratos

# Adicionar Kali ao firewall
sudo so-firewall includehost analyst 10.0.2.19
```

---

### 5. Problema de Redirecionamento de IP

**Sintoma:** Navegador acessava `https://10.0.2.15` mas era redirecionado para `https://10.152.152.9`

**Causa:** Security Onion configurado durante instalação com IP `10.152.152.9`

**Tentativas:**
- Adicionar entrada no `/etc/hosts` → Não funcionou
- Adicionar rota para `10.152.152.0/24` → Não funcionou (interface não ativa)

**Solução Final:** Túnel SSH
```bash
# No Kali
ssh -L 8443:localhost:443 vboxuser@10.0.2.15

# Em outro terminal
firefox https://localhost:8443
```

---

## ✅ Configuração Final Funcionando

### Topologia de Rede:

```
┌─────────────────┐
│   Kali Linux    │
│   10.0.2.19     │ ──┐
└─────────────────┘   │
                      │
┌─────────────────┐   │    ┌──────────────────┐
│ Metasploitable  │   ├────│  Rede NAT        │
│   10.0.2.20     │ ──┘    │  LabNetwork      │
└─────────────────┘        │  10.0.2.0/24     │
                           └──────────────────┘
┌─────────────────┐              │
│ Security Onion  │              │
│   10.0.2.15     │ ─────────────┘
│ (via SSH tunnel)│
└─────────────────┘
```

### IPs Finais:
- **Kali:** `10.0.2.19` (eth0)
- **Metasploitable:** `10.0.2.20` (eth0)
- **Security Onion:** `10.0.2.15` (enp0s3)

### Acesso à Interface Web:
```bash
# No Kali - Terminal 1
ssh -L 8443:localhost:443 vboxuser@10.0.2.15

# No Kali - Terminal 2
firefox https://localhost:8443
```

---

## 🧪 Testes do Laboratório

### 1. Verificar Conectividade:
```bash
# Do Kali
ping 10.0.2.15  # Security Onion
ping 10.0.2.20  # Metasploitable
```

### 2. Gerar Tráfego Malicioso:
```bash
# Scan de portas
nmap -sV -A 10.0.2.20

# SQL Injection simulado
curl "http://10.0.2.20/?id=1' OR '1'='1"

# Exploit com Metasploit
msfconsole -q
use exploit/multi/samba/usermap_script
set RHOST 10.0.2.20
exploit
```

### 3. Verificar Alertas:
- Acessar `https://localhost:8443` no Kali
- Ir para aba **"Alerts"**
- Aguardar 2-3 minutos após os ataques
- Verificar alertas de Port Scan, Nmap, Exploits

---

## 📝 Comandos de Verificação

### Security Onion:
```bash
# Ver status dos serviços
sudo so-status

# Ver portas abertas
sudo netstat -tlnp | grep 443

# Ver IPs configurados
ip addr show

# Ver logs
sudo docker logs so-nginx --tail 50
sudo tail -f /opt/so/log/so-minion.log
```

### Kali:
```bash
# Ver interfaces
ip addr show

# Ver rotas
ip route

# Testar conectividade
ping 10.0.2.15
curl -k https://10.0.2.15
```

### Metasploitable:
```bash
# Ver IP
ifconfig eth0

# Ver serviços rodando
netstat -tulpn | grep LISTEN
ps aux | grep apache
ps aux | grep mysql
```

---

## ⚠️ Problemas Conhecidos

1. **Conflito de IPs:** Kali e Security Onion inicialmente com mesmo IP (`10.0.2.15`)
2. **Redirecionamento:** Security Onion redireciona para IP configurado na instalação
3. **Firewall:** Security Onion bloqueia acesso por padrão (necessário `so-firewall includehost`)
4. **Serviços Metasploitable:** Não iniciam automaticamente após boot

---

## 🎯 Lições Aprendidas

1. **Rede NAT vs Rede Interna:** Rede NAT permite comunicação entre VMs + internet
2. **Modo Promíscuo:** Necessário apenas no Security Onion para captura de tráfego
3. **IPs Únicos:** Cada VM precisa de IP único na mesma rede
4. **Firewall Security Onion:** Sempre adicionar IPs permitidos com `so-firewall`
5. **Túnel SSH:** Solução rápida para problemas de redirecionamento

---

## 📚 Arquivos de Referência Criados

1. `/home/projects/scrap/guia_security_onion_primeiros_passos.md` - Guia de uso do Security Onion
2. `/home/projects/scrap/configurar_metasploitable_lab.md` - Setup do Metasploitable
3. `/home/projects/scrap/diagnostico_rede_lab.md` - Diagnóstico de problemas de rede
4. `/home/projects/scrap/solucao_final_security_onion.md` - Soluções para acesso web

---

## ✅ Status Final

- ✅ Kali consegue pingar Security Onion e Metasploitable
- ✅ Kali tem acesso à internet
- ✅ Metasploitable com serviços vulneráveis rodando
- ✅ Security Onion capturando tráfego
- ✅ Interface web acessível via túnel SSH
- ⏳ Alertas sendo gerados (aguardar testes)

---

**Próximo Passo:** Executar ataques do Kali ao Metasploitable e verificar alertas no Security Onion!
