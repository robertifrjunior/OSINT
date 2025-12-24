# Sistema de Pentest - Toolkit Completo

Sistema completo para profissionais de segurança realizarem Google Dorks, Web Scraping e consultas ao guia de análise de vulnerabilidades.

⚠️ **AVISO LEGAL**: Esta ferramenta deve ser usada apenas em sistemas para os quais você tem autorização explícita. O uso não autorizado é ILEGAL.

## Funcionalidades

### 1. Google Dorks
- 12 templates pré-configurados de Google Dorks
- Busca por arquivos sensíveis, diretórios expostos, painéis admin, backups, etc.
- Geração automática de URLs de busca

### 2. Web Scraper
- Escaneamento de diretórios em servidores web
- Detecção de status HTTP (200, 403, 404, etc.)
- Lista customizável ou padrão de diretórios
- Informações sobre servidor e tamanho de resposta

### 3. Guia de Análise de Vulnerabilidades
Guia completo em português com 6 fases de pentest:
- **Reconhecimento**: whois, nslookup, dig, theHarvester, subfinder, amass
- **Escaneamento**: nmap, masscan, nikto
- **Enumeração Web**: gobuster, dirb, wpscan, ffuf, whatweb
- **Análise de Vulnerabilidades**: sqlmap, xsstrike, nuclei, burp suite, OWASP ZAP
- **Exploração**: metasploit, searchsploit, hydra
- **Pós-Exploração**: linpeas, winpeas, netcat

Cada comando inclui:
- Nome da ferramenta
- Comando completo
- Explicação detalhada do que faz
- Exemplo prático de uso

## Instalação

```bash
# Clone ou baixe o projeto
cd /home/projects/scrap

# Instale as dependências
pip install -r requirements.txt

# Torne o script executável
chmod +x pentest_toolkit.py
```

## Uso

```bash
python3 pentest_toolkit.py
```

### Menu Principal

```
1. Google Dorks - Gerar dorks personalizados para busca no Google
2. Web Scraper - Escanear diretórios em servidores web
3. Guia de Análise de Vulnerabilidades - Consultar comandos e explicações
4. Sair
```

## Exemplos de Uso

### Google Dorks
```
Escolha: 1
Dork: 3 (Painéis de login)
Alvo: example.com
Resultado: site:example.com inurl:admin OR inurl:login OR inurl:portal
```

### Web Scraper
```
Escolha: 2
URL: http://example.com
Diretórios: admin, login, backup (ou use lista padrão)
Resultado: Status de cada diretório encontrado
```

### Guia de Vulnerabilidades
```
Escolha: 3
Resultado: Guia completo com todas as fases e comandos explicados
```

## Estrutura do Projeto

```
scrap/
├── pentest_toolkit.py    # Script principal
├── requirements.txt      # Dependências Python
└── README.md            # Esta documentação
```

## Dependências

- Python 3.x
- requests
- urllib3

## Sequência Recomendada de Pentest

1. **Reconhecimento** → Coletar informações sobre o alvo
2. **Escaneamento** → Identificar serviços e portas abertas
3. **Enumeração Web** → Descobrir recursos e tecnologias web
4. **Análise de Vulnerabilidades** → Detectar falhas de segurança
5. **Exploração** → Explorar vulnerabilidades (apenas com autorização)
6. **Pós-Exploração** → Manter acesso e escalar privilégios

## Avisos Importantes

- ⚠️ Use apenas em ambientes autorizados
- ⚠️ Obtenha permissão por escrito antes de testar
- ⚠️ Respeite as leis locais e internacionais
- ⚠️ Não use para atividades maliciosas

## Licença

Este projeto é disponibilizado apenas para fins educacionais e profissionais autorizados.

---

**Desenvolvido para profissionais de segurança da informação**
