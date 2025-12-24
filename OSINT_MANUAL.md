# 🛡️ Manual Definitivo: Nmap & OSINT Avançado

Este manual fornece comandos detalhados para reconhecimento e enumeração, classificados pelo risco de derrubar serviços (DoS) ou ser detectado.

## 🚦 Legenda de Segurança

| Ícone | Nível | Descrição |
| :---: | :--- | :--- |
| 🟢 | **SEGURO (Safe)** | Baixo risco de detecção. Risco ZERO de derrubar serviços. Pode rodar em produção. |
| 🟡 | **MODERADO (Caution)** | Risco médio de detecção. Pode causar lentidão em redes frágeis ou IoT. |
| 🔴 | **PERIGOSO (Risky)** | Alto risco de derrubar serviços (DoS). Gera muitos logs. Use apenas com autorização explícita. |

---

## 🗺️ Nmap: O Guia Completo

### 1. Host Discovery (Descobrir Ativos)
*Objetivo: Listar máquinas ligadas sem escanear portas.*

*   🟢 **Ping Sweep (ICMP):**
    ```bash
    nmap -sn -PE 192.168.1.0/24
    ```
    *   `-sn`: Ping scan (não escaneia portas).
    *   `-PE`: ICMP Echo (ping padrão).

*   🟡 **Firewall Bypass (TCP SYN Ping):**
    ```bash
    nmap -sn -PS22,80,443,3389 192.168.1.0/24
    ```
    *   `-PS`: Envia pacotes SYN (início de conexão) para portas comuns. Se responder, está vivo.

*   🟢 **List Scan (Silencioso):**
    ```bash
    nmap -sL 192.168.1.0/24
    ```
    *   Apenas lista IPs e tenta resolver DNS. Não envia pacotes para o alvo.

### 2. Port Scanning (Descobrir Serviços)

*   🟢 **TCP Connect Scan (Padrão para Proxychains/Tor):**
    ```bash
    nmap -sT -Pn -p- 192.168.1.10
    ```
    *   `-sT`: Completa o handshake TCP (SYN -> SYN/ACK -> ACK). Mais lento, mas funciona via proxy.
    *   `-Pn`: Não pinga antes (assume que está online). Essencial para Tor.

*   🟡 **SYN Scan (Stealth - Requer Root):**
    ```bash
    sudo nmap -sS 192.168.1.10
    ```
    *   `-sS`: Não completa a conexão (SYN -> SYN/ACK -> RST). Mais rápido e "furtivo".

*   🔴 **UDP Scan (Lento e Perigoso):**
    ```bash
    sudo nmap -sU --top-ports 100 192.168.1.10
    ```
    *   `-sU`: Escaneia UDP. Pode derrubar serviços frágeis (ex: impressoras, IoT).

### 3. Timing & Performance (Evitando DoS)

*   🟢 **Paranoid/Sneaky (IDS Evasion):**
    ```bash
    nmap -T0 192.168.1.10  # (Paranoid - 1 pacote a cada 5 min)
    nmap -T1 192.168.1.10  # (Sneaky - 1 pacote a cada 15 seg)
    ```

*   🟡 **Normal/Aggressive (Padrão):**
    ```bash
    nmap -T3 192.168.1.10  # (Normal - Padrão)
    nmap -T4 192.168.1.10  # (Aggressive - Rápido, recomendado para redes modernas)
    ```

*   🔴 **Insane (Risco de DoS):**
    ```bash
    nmap -T5 192.168.1.10
    ```
    *   ⚠️ **PERIGO:** Pode derrubar firewalls, roteadores domésticos e serviços legados. Perde pacotes e precisão.

### 4. Scripts NSE (Nmap Scripting Engine)

*   🟢 **Safe & Default:**
    ```bash
    nmap -sC 192.168.1.10
    # Equivalente a: nmap --script=default
    ```

*   🟡 **Vulnerability Scan (Genérico):**
    ```bash
    nmap --script=vuln 192.168.1.10
    ```

*   🔴 **Exploits Específicos (PERIGO):**
    ```bash
    # EternalBlue (SMB) - Pode crashar Windows antigos
    nmap --script smb-vuln-ms17-010 192.168.1.10
    
    # Brute Force (Gera milhares de logs)
    nmap --script ssh-brute 192.168.1.10
    
    # DoS Check (Pode derrubar o serviço)
    nmap --script dos 192.168.1.10
    ```

### 5. Evasão de Firewall/IDS

*   🟡 **Fragmentação de Pacotes:**
    ```bash
    sudo nmap -f 192.168.1.10
    ```
    *   Divide pacotes em pedaços menores para passar por filtros simples.

*   🟡 **Decoy (Iscas):**
    ```bash
    sudo nmap -D RND:10 192.168.1.10
    ```
    *   Gera 10 IPs falsos junto com o seu. O IDS não sabe qual é o atacante real.

*   🟡 **Source Port Manipulation:**
    ```bash
    sudo nmap --source-port 53 192.168.1.10
    ```
    *   Tenta enganar o firewall fingindo ser tráfego DNS (porta 53).

---

## 🕵️ OSINT: Reconhecimento Passivo
*Objetivo: Coletar dados sem tocar diretamente na infraestrutura do alvo.*

### 1. TheHarvester (Emails & Subdomínios)
*   🟢 **Uso Básico:**
    ```bash
    theHarvester -d empresa.com -b all -l 500
    ```
    *   `-b all`: Busca em todas as fontes (Google, Bing, LinkedIn, etc).
    *   `-l 500`: Limita a 500 resultados.

### 2. Amass (Mapeamento de Superfície)
*   🟢 **Modo Passivo (Seguro):**
    ```bash
    amass enum -passive -d empresa.com
    ```
    *   Apenas consulta APIs e bases de dados. Não conecta no alvo.

*   🟡 **Modo Ativo (Conecta no alvo):**
    ```bash
    amass enum -active -d empresa.com
    ```
    *   Valida se os subdomínios existem e tenta resolver DNS e certificados.

### 3. Google Dorks (Busca Avançada)
*   🟢 **Arquivos Sensíveis:**
    ```text
    site:empresa.com filetype:pdf
    site:empresa.com filetype:xls "password"
    site:empresa.com filetype:conf
    ```
*   🟢 **Páginas de Login:**
    ```text
    site:empresa.com inurl:login
    site:empresa.com inurl:admin
    ```

---

## 🌐 Enumeração Web (Reconhecimento Ativo)

### 1. Gobuster (Diretórios e Arquivos)
*   🟡 **Scan Padrão:**
    ```bash
    gobuster dir -u http://site.com -w /usr/share/wordlists/dirb/common.txt
    ```

*   🔴 **Scan Agressivo (Risco de Bloqueio/DoS):**
    ```bash
    gobuster dir -u http://site.com -w big.txt -t 100
    ```
    *   `-t 100`: 100 threads simultâneas. Pode derrubar servidores web pequenos.

### 2. Nikto (Vulnerabilidades Web)
*   🔴 **Scan Completo (Muito Barulhento):**
    ```bash
    nikto -h http://site.com
    ```
    *   Gera milhares de requisições 404. Facilmente detectado por WAFs.

---

## 🧅 Uso com Tor/Proxychains

Para rodar qualquer ferramenta acima via Tor (anonimato):

1.  **Sempre use `-sT` e `-Pn` no Nmap:**
    ```bash
    proxychains4 nmap -sT -Pn -p 80,443 alvo.com
    ```
2.  **Não use `-sS` (SYN Scan) via Proxychains:**
    *   Proxychains não suporta manipulação de pacotes raw socket (necessário para SYN scan).
3.  **Ferramentas Go (Gobuster/Amass):**
    *   Funcionam bem, mas serão lentas. Aumente o timeout se possível.

---

## 🖥️ Interface Gráfica: Zenmap

Se preferir GUI, o **Zenmap** é o front-end oficial do Nmap.

1.  **Perfil "Intense Scan":** Equivalente a `nmap -T4 -A -v`. (🟡 Risco Moderado)
2.  **Perfil "Slow comprehensive scan":** Equivalente a `nmap -sS -sU -T4 -A -v -PE -PP -PS80,443 -PA3389 -PU40125 -PY -g 53 --script "default or (discovery and safe)"`. (🔴 Lento e Barulhento)

---

**⚠️ AVISO LEGAL:**
Este manual é para uso exclusivo em pentests autorizados. O uso dessas técnicas em redes sem permissão é crime.
