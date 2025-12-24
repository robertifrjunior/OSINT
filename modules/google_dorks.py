#!/usr/bin/env python3
"""
Google Dorks Module
Comprehensive Google Dorking for OSINT and security assessment
Supports both Red Team (offensive recon) and Blue Team (defensive audit)
"""

import urllib.parse
import time
from typing import Dict, List, Tuple, Optional


class GoogleDorks:
    """
    Google Dorks generator for security research and OSINT
    
    Blue Team Use: Verify if internal/sensitive data is exposed publicly
    Red Team Use: Reconnaissance and information gathering on authorized targets
    """
    
    def __init__(self):
        self.categorias = {
            "1": {
                "nome": "Arquivos Sensíveis (Básico)",
                "team": "red",
                "blue_use": "Verificar se arquivos internos estão expostos",
                "red_use": "Descobrir arquivos de configuração e dados sensíveis",
                "risk_level": "high",
                "dorks": {
                    "1": ("Bancos de dados SQL", 'site:{} ext:sql OR ext:db OR ext:sqlite'),
                    "2": ("Arquivos de ambiente", 'site:{} ext:env OR ext:envrc OR intext:".env"'),
                    "3": ("Arquivos de configuração", 'site:{} ext:config OR ext:conf OR ext:cfg'),
                    "4": ("Credenciais expostas", 'site:{} intext:"password" OR intext:"passwd" OR intext:"pwd" ext:txt'),
                    "5": ("Chaves privadas", 'site:{} ext:pem OR ext:key OR ext:ppk OR intext:"BEGIN RSA PRIVATE KEY"'),
                }
            },
            "2": {
                "nome": "Arquivos Sensíveis (Avançado)",
                "team": "red",
                "blue_use": "Auditoria de vazamento de credenciais",
                "red_use": "Coletar tokens, API keys e credenciais",
                "risk_level": "critical",
                "dorks": {
                    "1": ("API Keys e Tokens", 'site:{} intext:"api_key" OR intext:"apikey" OR intext:"api-key" OR intext:"access_token"'),
                    "2": ("Arquivos de credenciais AWS", 'site:{} intext:"aws_access_key_id" OR intext:"aws_secret_access_key"'),
                    "3": ("Tokens GitHub", 'site:{} intext:"github_token" OR intext:"gh_token" OR intext:"GITHUB_TOKEN"'),
                    "4": ("Chaves Firebase", 'site:{} intext:"firebase" ext:json OR intext:"firebaseConfig"'),
                    "5": ("Credenciais Database", 'site:{} intext:"DB_PASSWORD" OR intext:"DB_USERNAME" OR intext:"database_password"'),
                    "6": ("Arquivos .git expostos", 'site:{} inurl:.git intitle:"index of"'),
                    "7": ("Dumps SQL", 'site:{} intext:"-- phpMyAdmin SQL Dump" OR intext:"CREATE TABLE"'),
                    "8": ("Conexões MongoDB", 'site:{} intext:"mongodb://" OR intext:"mongo_uri"'),
                }
            },
            "3": {
                "nome": "Painéis de Administração",
                "team": "both",
                "blue_use": "Verificar painéis admin expostos sem autenticação",
                "red_use": "Enumerar interfaces administrativas",
                "risk_level": "high",
                "dorks": {
                    "1": ("WordPress Admin", 'site:{} inurl:wp-admin OR inurl:wp-login'),
                    "2": ("phpMyAdmin", 'site:{} inurl:phpMyAdmin OR intitle:"phpMyAdmin"'),
                    "3": ("cPanel", 'site:{} inurl:cpanel OR inurl:2083 OR inurl:2082'),
                    "4": ("Webmin", 'site:{} inurl:10000 intitle:"webmin"'),
                    "5": ("Admin genérico", 'site:{} inurl:admin OR inurl:administrator OR inurl:login'),
                    "6": ("Joomla Admin", 'site:{} inurl:administrator intext:"joomla"'),
                    "7": ("Drupal Admin", 'site:{} inurl:user/login intext:"drupal"'),
                    "8": ("Magento Admin", 'site:{} inurl:admin intext:"magento"'),
                }
            },
            "4": {
                "nome": "Diretórios Expostos",
                "team": "both",
                "blue_use": "Auditoria de directory listing habilitado",
                "red_use": "Descobrir arquivos através de listagem de diretórios",
                "risk_level": "medium",
                "dorks": {
                    "1": ("Index of /", 'site:{} intitle:"index of" OR intitle:"directory listing"'),
                    "2": ("Diretório de backups", 'site:{} intitle:"index of" inurl:backup'),
                    "3": ("Diretório de uploads", 'site:{} intitle:"index of" inurl:uploads OR inurl:files'),
                    "4": ("Diretório de logs", 'site:{} intitle:"index of" inurl:logs OR ext:log'),
                    "5": ("Diretório de admin", 'site:{} intitle:"index of" inurl:admin'),
                    "6": ("Diretório de config", 'site:{} intitle:"index of" inurl:config OR inurl:conf'),
                    "7": ("FTP aberto", 'site:{} intitle:"index of" inurl:ftp'),
                }
            },
            "5": {
                "nome": "Arquivos de Backup",
                "team": "red",
                "blue_use": "Verificar backups acessíveis publicamente",
                "red_use": "Localizar backups com informações sensíveis",
                "risk_level": "high",
                "dorks": {
                    "1": ("Backups básicos", 'site:{} ext:bak OR ext:backup OR ext:old OR ext:tmp'),
                    "2": ("SQL Backups", 'site:{} ext:sql.bak OR ext:sql.gz OR ext:sql.tar.gz'),
                    "3": ("Arquivos compactados", 'site:{} ext:zip OR ext:rar OR ext:tar OR ext:gz inurl:backup'),
                    "4": ("Shadow files", 'site:{} ext:shadow OR intext:"etc/shadow"'),
                    "5": ("Passwd files", 'site:{} intext:"etc/passwd"'),
                    "6": ("Arquivos .swp (Vim)", 'site:{} ext:swp OR ext:swo'),
                }
            },
            "6": {
                "nome": "Vulnerabilidades Web",
                "team": "red",
                "blue_use": "Identificar páginas com erros expostos",
                "red_use": "Encontrar vetores de ataque (SQLi, LFI, etc)",
                "risk_level": "critical",
                "dorks": {
                    "1": ("SQL Injection errors", 'site:{} intext:"SQL syntax error" OR intext:"mysql_fetch"'),
                    "2": ("PHP errors", 'site:{} intext:"Warning: " OR intext:"Fatal error:" ext:php'),
                    "3": ("Path disclosure", 'site:{} intext:"Warning: include" OR intext:"Warning: require"'),
                    "4": ("Directory traversal", 'site:{} inurl:../'),
                    "5": ("LFI vulnerável", 'site:{} inurl:include OR inurl:file= OR inurl:page= OR inurl:load='),
                    "6": ("Upload vulnerável", 'site:{} inurl:upload.php OR inurl:uploader.php'),
                    "7": ("phpinfo expostos", 'site:{} ext:php intitle:"phpinfo()"'),
                }
            },
            "7": {
                "nome": "Dispositivos IoT e Câmeras",
                "team": "both",
                "blue_use": "Inventariar dispositivos IoT expostos da organização",
                "red_use": "Descobrir dispositivos com segurança fraca",
                "risk_level": "high",
                "dorks": {
                    "1": ("Câmeras IP genéricas", 'inurl:"/view/index.shtml" OR inurl:"/viewer/live/index.html"'),
                    "2": ("WebcamXP", 'intitle:"webcamXP 5" OR intitle:"webcamXP"'),
                    "3": ("DVR Login", 'intitle:"DVR Login" OR inurl:"DVR.htm"'),
                    "4": ("Axis Cameras", 'inurl:axis-cgi/jpg OR intitle:"Live View / - AXIS"'),
                    "5": ("Mobotix Cameras", 'inurl:control/userimage.html'),
                    "6": ("Printers", 'intitle:"Printer Status" OR intitle:"Network Printer"'),
                    "7": ("Network Devices", 'intitle:"DD-WRT" OR intitle:"router login"'),
                }
            },
            "8": {
                "nome": "Documentos e Informações",
                "team": "both",
                "blue_use": "Verificar documentos confidenciais vazados",
                "red_use": "Coletar informações sobre target",
                "risk_level": "medium",
                "dorks": {
                    "1": ("PDFs confidenciais", 'site:{} ext:pdf confidencial OR privado OR restrito'),
                    "2": ("Documentos Word", 'site:{} ext:doc OR ext:docx confidencial'),
                    "3": ("Planilhas Excel", 'site:{} ext:xls OR ext:xlsx OR ext:csv'),
                    "4": ("Apresentações", 'site:{} ext:ppt OR ext:pptx'),
                    "5": ("Emails expostos", 'site:{} intext:"@{}" ext:txt OR ext:csv'),
                    "6": ("CVs e currículos", 'site:{} ext:pdf "curriculum vitae" OR "resume"'),
                }
            },
            "9": {
                "nome": "Cloud e Serviços",
                "team": "both",
                "blue_use": "Monitorar dados da empresa em cloud público",
                "red_use": "Descobrir recursos cloud mal configurados",
                "risk_level": "high",
                "dorks": {
                    "1": ("AWS S3 Buckets", 'site:s3.amazonaws.com "{}"'),
                    "2": ("Azure Blob Storage", 'site:blob.core.windows.net "{}"'),
                    "3": ("Google Cloud Storage", 'site:storage.googleapis.com "{}"'),
                    "4": ("Trello Boards", 'site:trello.com "{}"'),
                    "5": ("GitHub Repositories", 'site:github.com "{}"'),
                    "6": ("GitLab Projects", 'site:gitlab.com "{}"'),
                    "7": ("Pastebin", 'site:pastebin.com "{}"'),
                    "8": ("Jenkins expostos", 'site:{} inurl:8080 intitle:"Dashboard [Jenkins]"'),
                }
            },
            "10": {
                "nome": "SQL Injection - Parâmetros Vulneráveis",
                "team": "red",
                "blue_use": "Testar seus próprios endpoints contra SQLi",
                "red_use": "Encontrar páginas potencialmente vulneráveis a SQLi",
                "risk_level": "critical",
                "dorks": {
                    "1": ("PHP com ID (Clássico)", 'site:{} inurl:php?id='),
                    "2": ("ASP com ID", 'site:{} inurl:asp?id='),
                    "3": ("JSP com ID", 'site:{} inurl:jsp?id='),
                    "4": ("Produto/Item ID", 'site:{} inurl:product.php?id= OR inurl:item.php?id='),
                    "5": ("Notícias/Artigos ID", 'site:{} inurl:news.php?id= OR inurl:article.php?id='),
                    "6": ("Página genérica ID", 'site:{} inurl:page.php?id= OR inurl:index.php?id='),
                    "7": ("Categoria ID", 'site:{} inurl:category.php?id= OR inurl:cat.php?id='),
                    "8": ("Usuário/Perfil ID", 'site:{} inurl:user.php?id= OR inurl:profile.php?id='),
                    "9": ("Galeria/Imagem ID", 'site:{} inurl:gallery.php?id= OR inurl:image.php?id='),
                    "10": ("Download ID", 'site:{} inurl:download.php?id= OR inurl:file.php?id='),
                    "11": ("Todos parâmetros ID", 'site:{} inurl:"?id="'),
                    "12": ("Parâmetros múltiplos", 'site:{} inurl:"?id=" inurl:"&"'),
                }
            },
            "11": {
                "nome": "E-commerce e CMS",
                "team": "both",
                "blue_use": "Inventariar plataformas e versões em uso",
                "red_use": "Identificar CMS para exploração de vulnerabilidades conhecidas",
                "risk_level": "medium",
                "dorks": {
                    "1": ("OpenCart", 'site:{} inurl:"index.php?route=account/login"'),
                    "2": ("PrestaShop", 'site:{} inurl:"/adminxyz" intext:"prestashop"'),
                    "3": ("osCommerce", 'site:{} inurl:"admin/login.php" intext:"osCommerce"'),
                    "4": ("Shopify", 'site:{} inurl:".myshopify.com"'),
                    "5": ("WooCommerce", 'site:{} inurl:"wp-content/plugins/woocommerce"'),
                }
            },
            "12": {
                "nome": "Logs e Informações do Sistema",
                "team": "red",
                "blue_use": "Verificar se logs estão expostos publicamente",
                "red_use": "Extrair informações de sistema e credenciais de logs",
                "risk_level": "high",
                "dorks": {
                    "1": ("Apache logs", 'site:{} ext:log intext:"apache" OR intext:"access.log"'),
                    "2": ("Error logs", 'site:{} ext:log intext:"error" OR intext:"exception"'),
                    "3": ("Debug logs", 'site:{} ext:log intext:"debug"'),
                    "4": ("FTP logs", 'site:{} ext:log intext:"ftp"'),
                    "5": ("Mail logs", 'site:{} ext:log intext:"mail" OR intext:"smtp"'),
                    "6": ("System info", 'site:{} intext:"uname -a" OR intext:"Linux"'),
                }
            },
            "13": {
                "nome": "Busca Global (Sites Expostos - SEM alvo específico)",
                "global": True,
                "team": "both",
                "blue_use": "Monitoramento de vazamentos globais",
                "red_use": "Descoberta de alvos vulneráveis",
                "risk_level": "varies",
                "dorks": {
                    "1": ("Arquivos SQL expostos globalmente", 'ext:sql intext:"INSERT INTO" OR intext:"CREATE TABLE"'),
                    "2": ("Arquivos .env expostos", 'ext:env intext:"DB_PASSWORD" OR intext:"API_KEY"'),
                    "3": ("Git repositories expostos", 'intext:"index of /.git" "parent directory"'),
                    "4": ("Painéis admin sem proteção", 'intitle:"Admin Login" OR intitle:"Admin Panel" -site:github.com -site:stackoverflow.com'),
                    "5": ("phpMyAdmin expostos", 'inurl:phpMyAdmin intitle:"Welcome to phpMyAdmin"'),
                    "6": ("Logs de erro com credenciais", 'ext:log intext:"password" OR intext:"username"'),
                    "7": ("Backups de banco de dados", 'ext:sql.gz OR ext:sql.tar OR ext:sql.bak'),
                    "8": ("Arquivos de configuração XML", 'ext:xml intext:"password" OR intext:"connectionString"'),
                    "9": ("API Keys expostas", 'intext:"api_key" ext:json OR ext:txt OR ext:xml'),
                    "10": ("AWS Keys expostas", 'intext:"aws_access_key_id" OR intext:"aws_secret_access_key"'),
                    "11": ("Private Keys SSH", 'intitle:"index of" "BEGIN RSA PRIVATE KEY" OR "BEGIN DSA PRIVATE KEY"'),
                    "12": ("Senhas em arquivos txt", 'ext:txt intext:"password" OR intext:"senha" OR intext:"passwd"'),
                    "13": ("Dumps de database phpMyAdmin", 'intext:"-- phpMyAdmin SQL Dump" ext:sql OR ext:txt'),
                    "14": ("Diretórios de backup expostos", 'intitle:"index of" inurl:backup OR inurl:bak'),
                    "15": ("Credenciais FTP expostas", 'ext:cfg OR ext:conf intext:"ftp" intext:"password"'),
                    "16": ("Arquivos .htpasswd expostos", 'ext:htpasswd OR intext:"htpasswd"'),
                    "17": ("Conexões MongoDB expostas", 'intext:"mongodb://" intext:"@" ext:txt OR ext:log OR ext:conf'),
                    "18": ("Tokens GitHub expostos", 'intext:"github_token" OR intext:"gh_" OR intext:"ghp_"'),
                    "19": ("Chaves Firebase expostas", 'intext:"firebaseConfig" ext:json OR ext:html'),
                    "20": ("Arquivos .DS_Store expostos", 'intitle:"Index of /" ".DS_Store"'),
                    "21": ("Senhas de email expostas", 'ext:txt intext:"email" intext:"password" OR intext:"senha"'),
                    "22": ("Web shells backdoors", 'intext:"c99shell" OR intext:"r57shell" OR intext:"WSO shell"'),
                    "23": ("PHPInfo expostos", 'ext:php intitle:"phpinfo()" "PHP Version"'),
                    "24": ("Server status expostos", 'intitle:"Apache Status" "Server Version"'),
                    "25": ("Diretórios uploads expostos", 'intitle:"index of" inurl:uploads OR inurl:files'),
                    "26": ("Webcams IP abertas", 'inurl:"/view/index.shtml" OR inurl:"/viewer/live/index.html"'),
                    "27": ("DVR/NVR expostos", 'intitle:"DVR Login" OR intitle:"Network Camera"'),
                    "28": ("Printers expostos", 'intitle:"Printer Status" OR intitle:"HP LaserJet"'),
                    "29": ("Routers admin expostos", 'intitle:"Router Login" OR intitle:"DD-WRT"'),
                    "30": ("Banco de dados MySQL expostos", 'intitle:"phpMyAdmin" "running on" inurl:":3306"'),
                    "31": ("Jenkins sem autenticação", 'intitle:"Dashboard [Jenkins]" "Manage Jenkins"'),
                    "32": ("GitLab/GitHub backups", 'intext:"index of /" "gitlab-backup" OR "github-backup"'),
                    "33": ("Arquivos de sessão PHP", 'ext:sess OR ext:session intext:"username" OR intext:"password"'),
                    "34": ("Swagger UI expostos", 'inurl:"/swagger-ui.html" OR intitle:"Swagger UI"'),
                    "35": ("GraphQL introspection aberta", 'inurl:"/graphql" OR inurl:"/graphiql"'),
                    "36": ("S3 Buckets abertos", 'site:s3.amazonaws.com intitle:"Index of /"'),
                    "37": ("Azure Blob Storage exposto", 'site:blob.core.windows.net intitle:"Index of /"'),
                    "38": ("Google Cloud Storage exposto", 'site:storage.googleapis.com intitle:"Index of /"'),
                    "39": ("Pastebin com senhas", 'site:pastebin.com intext:"password" OR intext:"api_key"'),
                    "40": ("Trello boards públicos sensíveis", 'site:trello.com intext:"password" OR intext:"api" OR intext:"key"'),
                    "41": ("Documentos confidenciais PDF", 'ext:pdf intext:"confidential" OR intext:"secret" OR intext:"private"'),
                    "42": ("Planilhas com credenciais", 'ext:xls OR ext:xlsx intext:"password" OR intext:"username"'),
                    "43": ("Emails em arquivos CSV", 'ext:csv intext:"@" intext:"password"'),
                    "44": ("VPN configurações expostas", 'ext:pcf OR ext:ovpn intext:"password" OR intext:"auth"'),
                    "45": ("RDP connections expostas", 'ext:rdp intext:"full address"'),
                    "46": ("Elasticsearch sem auth", 'intitle:"Elasticsearch" "You Know, for Search"'),
                    "47": ("MongoDB sem auth", 'intitle:"MongoDB" "monitoring"'),
                    "48": ("Redis databases expostos", 'intitle:"Redis" "version"'),
                    "49": ("Kibana dashboards abertos", 'intitle:"Kibana" inurl:":5601"'),
                    "50": ("Grafana sem autenticação", 'intitle:"Grafana" inurl:":3000"'),
                }
            },
            "14": {
                "nome": "Busca por Tipo de Negócio/Setor",
                "global": True,
                "team": "both",
                "blue_use": "Monitorar exposição de setor específico",
                "red_use": "Descobrir alvos em setor vertical",
                "risk_level": "medium",
                "dorks": {
                    "1": ("Farmácias expostas", 'intitle:"farmácia" OR intitle:"farmacia" OR intitle:"drogaria" inurl:admin OR inurl:login OR inurl:painel'),
                    "2": ("Farmácias com dados sensíveis", 'intext:"farmácia" OR intext:"drogaria" ext:xls OR ext:xlsx OR ext:csv intext:"cpf" OR intext:"paciente"'),
                    "3": ("Consultórios médicos expostos", 'intitle:"consultório" OR intitle:"clinica médica" OR intitle:"clínica" inurl:admin OR inurl:sistema'),
                    "4": ("Prontuários médicos expostos", 'ext:pdf OR ext:doc intext:"prontuário" OR intext:"paciente" OR intext:"CRM" intext:"médico"'),
                    "5": ("Hospitais com sistemas expostos", 'intitle:"hospital" OR intitle:"pronto socorro" inurl:sistema OR inurl:admin OR inurl:his'),
                    "6": ("Laboratórios de análises", 'intitle:"laboratório" OR intitle:"laboratorio" inurl:resultado OR inurl:exame OR inurl:laudo'),
                    "7": ("Escolas e universidades", 'intitle:"sistema escolar" OR intitle:"portal do aluno" inurl:admin OR inurl:notas OR inurl:boletim'),
                    "8": ("Prefeituras e órgãos públicos", 'site:gov.br inurl:admin OR inurl:sistema OR inurl:portal intext:"usuário" OR intext:"senha"'),
                    "9": ("Cartórios expostos", 'intitle:"cartório" OR intitle:"registro civil" inurl:certidao OR inurl:sistema'),
                    "10": ("Escritórios de contabilidade", 'intitle:"contabilidade" OR intitle:"contador" ext:xls OR ext:xlsx intext:"cnpj" OR intext:"folha"'),
                    "11": ("Escritórios de advocacia", 'intitle:"advocacia" OR intitle:"advogados" ext:pdf intext:"processo" OR intext:"cliente"'),
                    "12": ("Imobiliárias expostas", 'intitle:"imobiliária" OR intitle:"imobiliaria" inurl:admin OR inurl:imoveis'),
                    "13": ("Hotéis e pousadas", 'intitle:"hotel" OR intitle:"pousada" OR intitle:"resort" inurl:reserva OR inurl:booking OR inurl:admin'),
                    "14": ("Restaurantes e delivery", 'intitle:"restaurante" OR intitle:"delivery" OR intitle:"cardápio" inurl:pedido OR inurl:admin'),
                    "15": ("Academias e centros fitness", 'intitle:"academia" OR intitle:"fitness" OR intitle:"personal" inurl:aluno OR inurl:matricula OR inurl:plano'),
                }
            },
            "15": {
                "nome": "Custom Dorks (Personalizado)",
                "custom": True,
                "team": "both",
                "blue_use": "Criar dorks específicos para sua organização",
                "red_use": "Dorks customizados para target específico",
                "risk_level": "varies"
            }
        }
    
    def menu_principal(self):
        """Menu principal de Google Dorks"""
        while True:
            print("\n" + "="*80)
            print("🔍 GOOGLE DORKS - MENU PRINCIPAL")
            print("="*80)
            print("\n[!] Uso Ético: Use apenas em alvos autorizados ou para auditoria defensiva")
            print()
            
            for key, categoria in self.categorias.items():
                team_icon = "🔴" if categoria.get("team") == "red" else "🔵" if categoria.get("team") == "blue" else "⚪"
                global_tag = " [GLOBAL]" if categoria.get("global") else ""
                custom_tag = " [PERSONALIZADO]" if categoria.get("custom") else ""
                print(f"{key}. {team_icon} {categoria['nome']}{global_tag}{custom_tag}")
            
            print(f"{len(self.categorias) + 1}. Voltar ao menu principal")
            print("="*80)
            
            escolha = input("\n[?] Escolha uma categoria: ").strip()
            
            if escolha in self.categorias:
                if self.categorias[escolha].get("custom"):
                    self.criar_dork_personalizado()
                elif self.categorias[escolha].get("global"):
                    self.menu_categoria_global(escolha)
                else:
                    self.menu_categoria(escolha)
            elif escolha == str(len(self.categorias) + 1):
                break
            else:
                print("\n[-] Opção inválida!")
    
    def menu_categoria(self, categoria_id: str):
        """Menu para categoria específica (com domínio alvo)"""
        categoria = self.categorias[categoria_id]
        
        print(f"\n{'='*80}")
        print(f"CATEGORIA: {categoria['nome']}")
        print(f"{'='*80}")
        print(f"🔵 Blue Team: {categoria.get('blue_use', 'N/A')}")
        print(f"🔴 Red Team: {categoria.get('red_use', 'N/A')}")
        print(f"⚠️  Risk Level: {categoria.get('risk_level', 'medium').upper()}")
        print(f"{'='*80}")
        
        alvo = input(f"\n[?] Digite o domínio alvo (ex: example.com): ").strip()
        if not alvo:
            print("[-] Domínio é obrigatório!")
            return
        
        while True:
            print("\n" + "="*80)
            print(f"CATEGORIA: {categoria['nome']} | Alvo: {alvo}")
            print("="*80)
            
            for key, (nome, _) in categoria['dorks'].items():
                print(f"{key}. {nome}")
            
            print(f"{len(categoria['dorks']) + 1}. Gerar TODOS os dorks desta categoria")
            print(f"{len(categoria['dorks']) + 2}. Voltar")
            print("="*80)
            
            escolha = input("\n[?] Escolha um dork: ").strip()
            
            if escolha in categoria['dorks']:
                self.gerar_e_exibir(categoria['dorks'][escolha], alvo)
            elif escolha == str(len(categoria['dorks']) + 1):
                self.gerar_todos(categoria, alvo)
            elif escolha == str(len(categoria['dorks']) + 2):
                break
            else:
                print("\n[-] Opção inválida!")
    
    def menu_categoria_global(self, categoria_id: str):
        """Menu para categoria global (sem domínio específico)"""
        categoria = self.categorias[categoria_id]
        
        while True:
            print("\n" + "="*80)
            print(f"CATEGORIA: {categoria['nome']}")
            print("="*80)
            print("[!] ATENÇÃO: Estes dorks buscam QUALQUER site exposto na internet.")
            print("[!] NÃO requerem domínio alvo específico.")
            print(f"\n🔵 Blue Team: {categoria.get('blue_use', 'N/A')}")
            print(f"🔴 Red Team: {categoria.get('red_use', 'N/A')}")
            print("="*80)
            
            for key, (nome, _) in categoria['dorks'].items():
                print(f"{key}. {nome}")
            
            print(f"{len(categoria['dorks']) + 1}. Gerar TODOS os dorks desta categoria")
            print(f"{len(categoria['dorks']) + 2}. Voltar")
            print("="*80)
            
            escolha = input("\n[?] Escolha um dork: ").strip()
            
            if escolha in categoria['dorks']:
                self.gerar_e_exibir_global(categoria['dorks'][escolha])
            elif escolha == str(len(categoria['dorks']) + 1):
                self.gerar_todos_global(categoria)
            elif escolha == str(len(categoria['dorks']) + 2):
                break
            else:
                print("\n[-] Opção inválida!")
    
    def gerar_e_exibir_global(self, dork_info: Tuple[str, str]):
        """Gera e exibe dork global (sem alvo específico)"""
        nome, dork = dork_info
        url = self.gerar_url_busca(dork)
        
        print("\n" + "="*80)
        print(f"DORK GLOBAL: {nome}")
        print("="*80)
        print(f"Query: {dork}")
        print(f"URL:   {url}")
        print("="*80)
        print("\n[!] Este dork busca globalmente. Resultados podem incluir milhares de sites.")
        print("[!] Use com responsabilidade e apenas para fins legítimos.")
        
        salvar = input("\n[?] Salvar em arquivo? (s/n): ").strip().lower()
        if salvar == 's':
            self.salvar_dork(nome, dork, url, "global_scan")
    
    def gerar_todos_global(self, categoria: Dict):
        """Gera todos os dorks globais de uma categoria"""
        print("\n" + "="*80)
        print(f"GERANDO TODOS OS DORKS GLOBAIS: {categoria['nome']}")
        print("="*80)
        
        dorks_gerados = []
        for nome, dork in categoria['dorks'].values():
            url = self.gerar_url_busca(dork)
            dorks_gerados.append((nome, dork, url))
            print(f"\n[{len(dorks_gerados)}] {nome}")
            print(f"    {dork}")
        
        salvar = input(f"\n[?] Salvar todos os {len(dorks_gerados)} dorks em arquivo? (s/n): ").strip().lower()
        if salvar == 's':
            self.salvar_multiplos_dorks(categoria['nome'], dorks_gerados, "global_scan")
    
    def gerar_e_exibir(self, dork_info: Tuple[str, str], alvo: str):
        """Gera e exibe dork para alvo específico"""
        nome, template = dork_info
        dork = template.format(alvo)
        url = self.gerar_url_busca(dork)
        
        print("\n" + "="*80)
        print(f"DORK: {nome}")
        print("="*80)
        print(f"Alvo:  {alvo}")
        print(f"Query: {dork}")
        print(f"URL:   {url}")
        print("="*80)
        print("\n💡 Dica: Copie a URL e abra no navegador para ver resultados")
        print("💡 Use aspas para busca exata, - para excluir termos")
        
        salvar = input("\n[?] Salvar em arquivo? (s/n): ").strip().lower()
        if salvar == 's':
            self.salvar_dork(nome, dork, url, alvo)
    
    def gerar_todos(self, categoria: Dict, alvo: str):
        """Gera todos os dorks de uma categoria"""
        print("\n" + "="*80)
        print(f"GERANDO TODOS OS DORKS: {categoria['nome']}")
        print("="*80)
        
        dorks_gerados = []
        for nome, template in categoria['dorks'].values():
            dork = template.format(alvo)
            url = self.gerar_url_busca(dork)
            dorks_gerados.append((nome, dork, url))
            print(f"\n[{len(dorks_gerados)}] {nome}")
            print(f"    {dork}")
        
        salvar = input(f"\n[?] Salvar todos os {len(dorks_gerados)} dorks em arquivo? (s/n): ").strip().lower()
        if salvar == 's':
            self.salvar_multiplos_dorks(categoria['nome'], dorks_gerados, alvo)
    
    def criar_dork_personalizado(self):
        """Criar dork personalizado"""
        print("\n" + "="*80)
        print("CRIAR DORK PERSONALIZADO")
        print("="*80)
        print("\n💡 Operadores disponíveis:")
        print("  site:      - Limita busca a um site específico")
        print("  inurl:     - Busca termo na URL")
        print("  intext:    - Busca termo no corpo da página")
        print("  intitle:   - Busca termo no título da página")
        print("  filetype:  - Busca tipo de arquivo específico")
        print("  ext:       - Busca extensão de arquivo")
        print("  OR         - Operador lógico OU")
        print("  AND        - Operador lógico E")
        print("  -          - Excluir termo")
        print('  "termo"    - Busca exata')
        print("\n💡 Exemplos:")
        print('  site:example.com ext:pdf')
        print('  inurl:admin intext:"password"')
        print('  intitle:"index of" ext:sql')
        print("="*80)
        
        alvo = input("\n[?] Domínio alvo (deixe vazio para busca global): ").strip()
        dork_custom = input("[?] Digite seu dork personalizado: ").strip()
        
        if not dork_custom:
            print("[-] Dork não pode ser vazio!")
            return
        
        if alvo:
            dork_final = f"site:{alvo} {dork_custom}"
        else:
            dork_final = dork_custom
        
        url = self.gerar_url_busca(dork_final)
        
        print("\n" + "="*80)
        print("DORK PERSONALIZADO GERADO")
        print("="*80)
        print(f"Query: {dork_final}")
        print(f"URL:   {url}")
        print("="*80)
        
        salvar = input("\n[?] Salvar em arquivo? (s/n): ").strip().lower()
        if salvar == 's':
            self.salvar_dork("Custom Dork", dork_final, url, alvo if alvo else "custom")
    
    def salvar_dork(self, nome: str, dork: str, url: str, alvo: str):
        """Salva dork individual em arquivo"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"google_dork_{alvo}_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"GOOGLE DORK GERADO\n")
            f.write(f"{'='*80}\n")
            f.write(f"Tipo: {nome}\n")
            f.write(f"Alvo: {alvo}\n")
            f.write(f"Data: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"{'='*80}\n\n")
            f.write(f"Query:\n{dork}\n\n")
            f.write(f"URL:\n{url}\n")
        
        print(f"\n[+] Salvo em: {filename}")
    
    def salvar_multiplos_dorks(self, categoria: str, dorks: List[Tuple[str, str, str]], alvo: str):
        """Salva múltiplos dorks em arquivo"""
        timestamp = time.strftime("%Y%m%d_%H%M%S")
        filename = f"google_dorks_{alvo}_{timestamp}.txt"
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"GOOGLE DORKS COLLECTION\n")
            f.write(f"{'='*80}\n")
            f.write(f"Categoria: {categoria}\n")
            f.write(f"Alvo: {alvo}\n")
            f.write(f"Total: {len(dorks)} dorks\n")
            f.write(f"Data: {time.strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"{'='*80}\n\n")
            
            for i, (nome, dork, url) in enumerate(dorks, 1):
                f.write(f"{i}. {nome}\n")
                f.write(f"{'-'*80}\n")
                f.write(f"Query: {dork}\n")
                f.write(f"URL:   {url}\n\n")
        
        print(f"\n[+] Todos os dorks salvos em: {filename}")
    
    def gerar_url_busca(self, dork: str) -> str:
        """Gera URL de busca do Google com o dork"""
        return f"https://www.google.com/search?q={urllib.parse.quote(dork)}"


# Função de teste
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                         GOOGLE DORKS MODULE TEST                          ║
╚═══════════════════════════════════════════════════════════════════════════╝
    """)
    
    dorks = GoogleDorks()
    
    # Teste de geração de URL
    test_dork = 'site:example.com ext:sql'
    test_url = dorks.gerar_url_busca(test_dork)
    print(f"[TEST] Dork: {test_dork}")
    print(f"[TEST] URL:  {test_url}\n")
    
    # Menu principal
    dorks.menu_principal()
