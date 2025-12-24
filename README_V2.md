# Pentest Toolkit v2.1 - Consolidated Edition

## 🎯 Visão Geral

Toolkit de pentesting consolidado com **arquitetura modular**, combinando as melhores funcionalidades das versões 1 e 2, com classificação **Blue Team** (defensivo) e **Red Team** (ofensivo) para cada ferramenta.

**Versão:** 2.1.0  
**Data:** 2025-12-12

---

## ✨ Novidades v2.1

### Funcionalidades Consolidadas

- ✅ **Google Dorks OSINT** - 250+ dorks em 15 categorias
- ✅ **Web Scanner** - Security headers, tech detection, vulnerability scanning
- ✅ **Classificação Blue/Red Team** - Contexto de uso para cada ferramenta
- ✅ **Exemplos aprimorados** - Flags explicadas, múltiplos exemplos
- ✅ **Arquitetura modular** - Código organizado e manutenível

---

## 📁 Estrutura de Arquivos

```
pentest-toolkit/
├── pentest_toolkit_v2.py      # Main application (v2.1.0)
├── pentest_toolkit.py          # Original (mantido)
├── pentest_toolkit_v1_backup.py # Backup automático
├── modules/
│   ├── __init__.py
│   ├── google_dorks.py         # NEW: 250+ Google Dorks
│   ├── web_scanner.py          # NEW: Security scanner
│   ├── tool_database.py
│   ├── red_team.py
│   └── blue_team.py
├── data/
│   └── tools_database.json
└── requirements.txt
```

---

## 🚀 Instalação e Uso

### Requisitos

```bash
# Python 3.8+
sudo apt update
sudo apt install python3 python3-pip

# Instalar dependências
pip3 install -r requirements.txt
```

### Executar

```bash
# Modo interativo (recomendado)
python3 pentest_toolkit_v2.py

# Testar módulos individualmente
python3 modules/google_dorks.py
python3 modules/web_scanner.py
```

---

## 📚 Funcionalidades

### 1. 🔴 Red Team Operations (Offensive)

Operações ofensivas de pentest:

- **Guided Pentest Workflow** - Fluxo guiado completo
- **Reconnaissance** - OSINT, subdomain enum, etc
- **Scanning & Enumeration** - Port scanning, directory brute force
- **Vulnerability Analysis** - CVE scanning, web vulnerabilities
- **Exploitation** - Framework de exploração
- **Post-Exploitation** - Privilege escalation, persistence

### 2. 🔵 Blue Team Operations (Defensive)

Operações defensivas e auditoria:

- **Asset Discovery** - Inventário de rede
- **Vulnerability Assessment** - Scanning automatizado
- **Security Auditing** - Compliance checking
- **Network Monitoring** - Traffic analysis

### 3. 🔍 Google Dorks (OSINT)

Sistema completo de Google Dorking:

**15 Categorias:**
1. Arquivos Sensíveis (Básico) - 5 dorks
2. Arquivos Sensíveis (Avançado) - 8 dorks
3. Painéis de Administração - 8 dorks
4. Diretórios Expostos - 7 dorks
5. Arquivos de Backup - 6 dorks
6. Vulnerabilidades Web - 7 dorks
7. Dispositivos IoT e Câmeras - 7 dorks
8. Documentos e Informações - 6 dorks
9. Cloud e Serviços - 8 dorks (AWS, Azure, GCP, GitHub)
10. SQL Injection - Parâmetros - 12 dorks
11. E-commerce e CMS - 5 dorks
12. Logs e Sistema - 6 dorks
13. **Busca Global** - 50 dorks (sem alvo específico)
14. **Busca por Setor** - 15 dorks (saúde, educação, etc)
15. Custom Dorks - Criar seus próprios dorks

**Exemplos de uso:**
```
# Buscar arquivos SQL expostos
site:example.com ext:sql OR ext:db

# Buscar .env files
site:example.com ext:env intext:"DB_PASSWORD"

# Buscar painéis WordPress
site:example.com inurl:wp-admin

# Buscar AWS credentials (GLOBAL)
intext:"aws_access_key_id" OR intext:"aws_secret_access_key"
```

**Blue Team:** Verificar se dados internos estão expostos  
**Red Team:** Reconnaissance passivo, information gathering

### 4. 🌐 Web Scanner & Analysis

Scanner web para auditoria de segurança:

#### 4.1 Security Headers Audit

Verifica 7 headers críticos de segurança:
- Content-Security-Policy (CSP)
- Strict-Transport-Security (HSTS)
- X-Frame-Options
- X-Content-Type-Options
- X-XSS-Protection
- Referrer-Policy
- Permissions-Policy

**Risk scoring:** Critical / High / Medium / Low

#### 4.2 Technology Detection

Detecta:
- CMS: WordPress, Joomla, Drupal, Magento, PrestaShop
- Frameworks: Laravel, Django, React, Vue, Angular
- Libraries: jQuery, Bootstrap
- Servers: Nginx, Apache

#### 4.3 Basic Vulnerability Scan

Verifica 15+ vulnerabilidades:
- `.git` directory exposure
- `.env` file exposure
- `phpinfo()` exposure
- Backup files (`.bak`, `.sql`, `.zip`)
- Config files exposure
- Error message disclosure
- Comentários HTML sensíveis

#### 4.4 Directory Enumeration

Wordlists integradas:
- **Quick** (15 paths) - Arquivos críticos
- **Extended** (50 paths) - Scan completo
- **Custom** - Sua própria wordlist

#### 4.5 Full Website Analysis

Executa todas as verificações acima + relatório completo com recomendações.

**Blue Team:** Security audit, compliance checking  
**Red Team:** Web enumeration, attack surface mapping

---

## 💡 Exemplos de Uso

### Cenário 1: Blue Team - Auditoria Defensiva

```bash
# Iniciar toolkit
python3 pentest_toolkit_v2.py

# Selecionar: 3. Google Dorks
# Escolher: 13. Busca Global
# Executar dorks para verificar se dados da empresa estão vazados

# Depois: 4. Web Scanner
# 1. Security Headers Audit - Verificar compliance
# 3. Basic Vulnerability Scan - Identificar riscos
```

**Objetivo:** Identificar e corrigir vulnerabilidades antes que atacantes as descubram.

### Cenário 2: Red Team - Reconhecimento Ofensivo

```bash
# Iniciar toolkit
python3 pentest_toolkit_v2.py

# Selecionar: 1. Red Team Operations
# Executar: Guided Pentest Workflow
# Alvo: target.com

# Complementar com:
# 3. Google Dorks - Buscar informações públicas
# 4. Web Scanner - Enumerar tecnologias e vulnerabilidades
```

**Objetivo:** Mapear completamente a superfície de ataque do alvo autorizado.

### Cenário 3: OSINT - Information Gathering

```bash
# Google Dorks para empresa específica
python3 pentest_toolkit_v2.py
# → 3. Google Dorks
# → 9. Cloud e Serviços
# → Digite: empresa.com

# Resultados:
# - Repositórios GitHub
# - Buckets S3 expostos
# - Documentos vazados
# - Emails de funcionários
```

---

## 🎓 Diferenças Blue Team vs Red Team

### Blue Team (Defensivo) 🔵

**Objetivo:** Proteger a organização

**Atividades:**
- Auditoria de segurança
- Detecção de vulnerabilidades **internas**
- Monitoramento de exposição de dados
- Compliance e hardening
- Resposta a incidentes

**Exemplo com Google Dorks:**
```
# Verificar se credenciais da empresa estão vazadas
site:github.com "empresa.com" password
site:pastebin.com "empresa.com" api_key
```

### Red Team (Ofensivo) 🔴

**Objetivo:** Simular atacantes reais

**Atividades:**
- Reconhecimento de alvos **autorizados**
- Exploração de vulnerabilidades
- Penetration testing
- Social engineering
- Exfiltração de dados (simulada)

**Exemplo com Google Dorks:**
```
# Reconnaissance em alvo autorizado
site:target.com ext:sql
site:target.com inurl:admin
site:target.com intext:"powered by" version
```

---

## ⚠️ Uso Ético e Legal

**IMPORTANTE:**

- ✅ Use apenas em **alvos autorizados**
- ✅ Obtenha **permissão por escrito** antes de pentest
- ✅ Blue Team pode usar em **sistemas próprios**
- ❌ **NUNCA** use contra alvos não autorizados
- ❌ Uso não autorizado é **ILEGAL**

**Responsabilidade:**
- Você é responsável pelo uso desta ferramenta
- Violations podem resultar em processo criminal
- Esta ferramenta é para **educação e security research**

---

## 📊 Estatísticas

| Recurso | Quantidade |
|---------|------------|
| **Google Dorks** | 250+ validados |
| **Categorias Dorks** | 15 categorias |
| **Ferramentas Database** | 100+ tools |
| **Security Headers** | 7 verificados |
| **Tecnologias Detectáveis** | 14+ |
| **Vulnerabilidades Check** | 15+ |
| **Directory Paths** | 50+ integrados |

---

## 🔧 Troubleshooting

### Erro: Module not found

```bash
# Verificar estrutura de diretórios
ls modules/

# Re-instalar dependências
pip3 install -r requirements.txt
```

### Erro: Permission denied

```bash
# Algumas ferramentas precisam de sudo
sudo python3 pentest_toolkit_v2.py
```

### Testes de Validação

```bash
# Testar Google Dorks
python3 -c "from modules.google_dorks import GoogleDorks; g = GoogleDorks(); print(g.gerar_url_busca('site:example.com'))"

# Testar Web Scanner
python3 -c "from modules.web_scanner import WebScanner; s = WebScanner(); print('OK')"
```

---

## 🤝 Contribuindo

Sugestões de melhorias:

1. **Mais ferramentas** no database
2. **APIs externas** (Shodan, Censys, VirusTotal)
3. **Export** em JSON/CSV/HTML
4. **Relatórios automatizados**
5. **Scheduled scanning**

---

## 📝 Changelog

### v2.1.0 (2025-12-12)
- ➕ **NEW:** Google Dorks module (250+ dorks, 15 categorias)
- ➕ **NEW:** Web Scanner module (security audit completo)
- ✨ **IMPROVED:** Classificação Blue/Red Team
- ✨ **IMPROVED:** Exemplos aprimorados com flags explicadas
- 📚 **DOCS:** Walkthrough completo
- 🔧 **FIX:** KeyboardInterrupt handling

### v2.0.0
- Arquitetura modular
- Tool database JSON
- Red/Blue Team workflows

### v1.0.0
- Versão original monolítica
- Google Dorks
- Web Scraper

---

## 📄 Licença

Este projeto é para fins **educacionais** e de **security research**.

**Disclaimer:** Os autores não se responsabilizam por uso inadequado desta ferramenta.

---

## 📞 Suporte

Para dúvidas e sugestões:
- Consulte o `walkthrough.md` para guia detalhado
- Veja `implementation_plan.md` para arquitetura
- Check `task.md` para roadmap

---

**Developed with 🔐 for Security Researchers**
