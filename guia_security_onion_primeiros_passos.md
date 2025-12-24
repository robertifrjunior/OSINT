# 🛡️ Security Onion - Primeiros Passos

Agora que você conseguiu acessar o Security Onion, vamos aprender a usá-lo na prática!

## 🎯 O que o Security Onion Faz?

Ele **monitora o tráfego de rede** e **detecta atividades suspeitas** (ataques, malware, invasões).

---

## 📊 Interface Principal (SOC - Security Onion Console)

Quando você faz login, você vê 4 abas principais:

### 1. **Dashboards**
- Visão geral dos alertas e eventos
- Gráficos de tráfego de rede
- Top alertas disparados

### 2. **Alerts**
- Lista de alertas de segurança detectados pelo Suricata
- Cada alerta mostra: IP origem, IP destino, tipo de ataque

### 3. **Hunt**
- Ferramenta para "caçar" ameaças manualmente
- Busca por IPs, domínios, hashes de arquivos
- Análise de logs do Zeek

### 4. **PCAP**
- Captura de pacotes de rede (como Wireshark)
- Permite baixar e analisar o tráfego completo

---

## 🧪 Laboratório Prático: Gerar Tráfego e Ver Alertas

### Passo 1: Gerar Tráfego Malicioso do Kali

No seu **Kali Linux**, execute estes comandos para gerar tráfego que o Security Onion vai detectar:

```bash
# 1. Scan de portas (vai gerar alerta de Port Scan)
nmap -sS 10.152.152.9

# 2. Tentar explorar vulnerabilidade (vai gerar alerta de exploit)
msfconsole -q -x "use auxiliary/scanner/http/dir_scanner; set RHOSTS 10.152.152.9; run; exit"

# 3. Fazer requisições HTTP suspeitas
curl http://10.152.152.9/../../etc/passwd
curl http://10.152.152.9/admin.php
curl http://10.152.152.9/?id=1' OR '1'='1
```

### Passo 2: Ver os Alertas no Security Onion

1. Volte para a interface web do Security Onion
2. Clique na aba **"Alerts"**
3. Aguarde 1-2 minutos (o Suricata processa os pacotes)
4. Você verá alertas como:
   - `ET SCAN Nmap Scripting Engine User-Agent Detected`
   - `ET WEB_SERVER Possible SQL Injection Attempt`
   - `ET POLICY HTTP Request to Suspicious URI`

### Passo 3: Investigar um Alerta

1. Clique em um alerta para expandir
2. Você verá:
   - **Source IP:** IP do Kali (10.152.152.11)
   - **Destination IP:** IP do Security Onion (10.152.152.9)
   - **Payload:** O que foi enviado na requisição
3. Clique em **"PCAP"** para ver os pacotes completos

---

## 🔍 Usando o Kibana (Análise Avançada)

O Security Onion usa o **Kibana** para visualizar logs do Zeek.

### Como Acessar:

1. Na interface do SOC, clique em **"Kibana"** no menu superior
2. Ou acesse diretamente: `https://10.152.152.9/kibana`

### O que Fazer no Kibana:

1. Vá em **"Discover"**
2. Selecione o índice `zeek-*`
3. Você verá todos os logs de conexões de rede:
   - Conexões HTTP
   - DNS queries
   - Conexões SSH
   - Transferências de arquivos

### Exemplo de Busca:

No campo de busca do Kibana, digite:
```
source.ip: "10.152.152.11"
```

Isso mostra **todo o tráfego** originado do seu Kali.

---

## 🎓 Próximos Passos para Aprender

### 1. **Ataque uma VM Vulnerável e Monitore**

Monte este cenário:
- **Kali:** Atacante
- **Metasploitable 2:** Vítima
- **Security Onion:** Monitor (escutando o tráfego entre os dois)

**Como Configurar:**
1. Baixe o Metasploitable 2
2. Coloque na mesma rede interna que o Kali
3. Configure o Security Onion para monitorar essa rede (Adaptador 2 em modo promíscuo)

**Ataques para Testar:**
```bash
# Do Kali, atacar o Metasploitable
nmap -A 192.168.56.10
msfconsole -x "use exploit/multi/samba/usermap_script; set RHOST 192.168.56.10; exploit"
```

**No Security Onion:**
- Você verá os alertas de exploit
- Poderá analisar o tráfego completo da invasão

### 2. **Criar Regras Personalizadas no Suricata**

Aprenda a criar suas próprias regras de detecção:

```bash
# No Security Onion, editar regras locais
sudo vi /opt/so/rules/nids/local.rules
```

Exemplo de regra personalizada:
```
alert http any any -> any any (msg:"Possível ataque SQLi detectado"; content:"' OR '1'='1"; sid:1000001; rev:1;)
```

Depois, recarregue as regras:
```bash
sudo so-rule-update
```

### 3. **Estudar Logs do Zeek**

O Zeek gera logs detalhados de:
- `conn.log` - Todas as conexões
- `http.log` - Requisições HTTP
- `dns.log` - Queries DNS
- `files.log` - Arquivos transferidos

Acesse via Kibana e aprenda a correlacionar eventos.

---

## 📚 Recursos para Aprender Mais

1. **Documentação Oficial:** [docs.securityonion.net](https://docs.securityonion.net)
2. **YouTube:** Procure por "Security Onion Tutorial"
3. **TryHackMe:** Sala "Snort" e "Zeek" (ensina IDS/IPS)
4. **Prática:** Ataque VMs vulneráveis e analise os alertas

---

## 🎯 Resumo do Fluxo de Trabalho

1. **Gerar Tráfego:** Faça scans, exploits ou navegação no Kali
2. **Aguardar Processamento:** 1-2 minutos para o Suricata/Zeek processar
3. **Ver Alertas:** Aba "Alerts" no SOC
4. **Investigar:** Clicar no alerta → Ver detalhes → Baixar PCAP
5. **Análise Profunda:** Usar Kibana para correlacionar eventos

---

Agora você tem um laboratório completo de Blue Team! 🛡️
