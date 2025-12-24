#!/usr/bin/env python3
"""
Web Scanner Module
Comprehensive web security scanning and analysis
Supports both Red Team (offensive enumeration) and Blue Team (defensive audit)
"""

import requests
import re
import warnings
from typing import List, Dict, Callable
from urllib.parse import urljoin

warnings.filterwarnings('ignore', message='Unverified HTTPS request')


class WebScanner:
    """
    Web Security Scanner for recon and auditing
    
    Blue Team Use: Security audit, compliance checking, vulnerability assessment
    Red Team Use: Web enumeration, technology fingerprinting, attack surface mapping
    """
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        # Technology detection patterns
        self.tech_detection_patterns = {
            'WordPress': r'wp-content|wp-includes|wordpress',
            'Joomla': r'joomla|media/jui|components/com_',
            'Drupal': r'drupal|sites/all/modules',
            'Magento': r'magento|mage/|skin/frontend',
            'PrestaShop': r'prestashop|modules/|themes/',
            'Laravel': r'laravel|_token',
            'Django': r'django|csrfmiddlewaretoken',
            'React': r'react|__REACT',
            'Vue.js': r'vue\.js|__vue',
            'Angular': r'angular|ng-app',
            'jQuery': r'jquery',
            'Bootstrap': r'bootstrap',
            'Nginx': r'nginx',
            'Apache': r'apache'
        }
    
    def verificar_url(self, url: str) -> Dict:
        """
        Verifica acessibilidade de URL
        
        Args:
            url: URL completa a verificar
        
        Returns:
            Dict com status, tamanho, server, etc
        
        Blue Team: Verificar disponibilidade de recursos
        Red Team: Enumerar endpoints válidos
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10, verify=False, allow_redirects=True)
            return {
                'url': url,
                'status': response.status_code,
                'tamanho': len(response.content),
                'server': response.headers.get('Server', 'Desconhecido'),
                'content_type': response.headers.get('Content-Type', 'Desconhecido'),
                'sucesso': True,
                'response': response
            }
        except Exception as e:
            return {
                'url': url,
                'erro': str(e),
                'sucesso': False
            }
    
    def check_security_headers(self, url: str) -> Dict:
        """
        Verifica cabeçalhos de segurança HTTP
        
        Args:
            url: URL do site a verificar
        
        Returns:
            Dict com status dos security headers
        
        Blue Team: Auditoria de compliance e hardening
        Red Team: Identificar configurações fracas de segurança
        
        Exemplo:
            scanner = WebScanner()
            headers = scanner.check_security_headers("https://example.com")
            for header, valor in headers['headers'].items():
                print(f"{header}: {valor}")
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10, verify=False)
            headers = response.headers
            
            security_headers = {
                'Content-Security-Policy': {
                    'value': headers.get('Content-Security-Policy', '❌ Ausente'),
                    'risk': 'High' if 'Content-Security-Policy' not in headers else 'Low',
                    'description': 'Previne XSS, clickjacking e injeção de dados'
                },
                'Strict-Transport-Security': {
                    'value': headers.get('Strict-Transport-Security', '❌ Ausente'),
                    'risk': 'Medium' if 'Strict-Transport-Security' not in headers else 'Low',
                    'description': 'Força HTTPS e previne downgrade attacks'
                },
                'X-Frame-Options': {
                    'value': headers.get('X-Frame-Options', '❌ Ausente'),
                    'risk': 'Medium' if 'X-Frame-Options' not in headers else 'Low',
                    'description': 'Previne clickjacking'
                },
                'X-Content-Type-Options': {
                    'value': headers.get('X-Content-Type-Options', '❌ Ausente'),
                    'risk': 'Low' if 'X-Content-Type-Options' not in headers else 'Low',
                    'description': 'Previne MIME type sniffing'
                },
                'X-XSS-Protection': {
                    'value': headers.get('X-XSS-Protection', '❌ Ausente'),
                    'risk': 'Low' if 'X-XSS-Protection' not in headers else 'Low',
                    'description': 'Habilita filtro XSS do navegador (deprecated, use CSP)'
                },
                'Referrer-Policy': {
                    'value': headers.get('Referrer-Policy', '❌ Ausente'),
                    'risk': 'Low' if 'Referrer-Policy' not in headers else 'Low',
                    'description': 'Controla informações de referência enviadas'
                },
                'Permissions-Policy': {
                    'value': headers.get('Permissions-Policy', '❌ Ausente'),
                    'risk': 'Low' if 'Permissions-Policy' not in headers else 'Low',
                    'description': 'Controla features do navegador (camera, geolocation, etc)'
                }
            }
            
            # Análise de risco geral
            missing_critical = sum(1 for h in security_headers.values() if h['risk'] == 'High' and '❌' in h['value'])
            missing_medium = sum(1 for h in security_headers.values() if h['risk'] == 'Medium' and '❌' in h['value'])
            
            return {
                'sucesso': True,
                'headers': security_headers,
                'risk_score': missing_critical * 3 + missing_medium * 2,
                'risk_level': 'Critical' if missing_critical > 0 else 'Medium' if missing_medium > 1 else 'Low'
            }
        except Exception as e:
            return {'sucesso': False, 'erro': str(e)}
    
    def detect_technologies(self, url: str) -> List[str]:
        """
        Detecta tecnologias usadas no site
        
        Args:
            url: URL do site a analisar
        
        Returns:
            Lista de tecnologias detectadas
        
        Blue Team: Inventário de ativos e tecnologias
        Red Team: Fingerprinting para exploits específicos
        
        Exemplo:
            scanner = WebScanner()
            techs = scanner.detect_technologies("https://wordpress.com")
            # Output: ['WordPress', 'jQuery', 'Apache', ...]
        """
        try:
            response = requests.get(url, headers=self.headers, timeout=10, verify=False)
            techs = []
            
            # Detectar por padrões no HTML
            for tech, pattern in self.tech_detection_patterns.items():
                if re.search(pattern, response.text, re.I):
                    techs.append(tech)
            
            # Detectar por headers HTTP
            if 'X-Powered-By' in response.headers:
                techs.append(f"X-Powered-By: {response.headers['X-Powered-By']}")
            
            if 'Server' in response.headers:
                server = response.headers['Server']
                if server not in [t.split(': ')[1] if ': ' in t else t for t in techs]:
                    techs.append(f"Server: {server}")
            
            # Detectar CMS por meta tags
            meta_generator = re.search(r'<meta name="generator" content="([^"]+)"', response.text, re.I)
            if meta_generator:
                techs.append(f"Generator: {meta_generator.group(1)}")
            
            return techs if techs else ['Não detectado']
        except Exception as e:
            return [f'Erro: {str(e)}']
    
    def check_basic_vulnerabilities(self, url: str) -> List[Dict]:
        """
        Verifica vulnerabilidades básicas comuns
        
        Args:
            url: URL base do site
        
        Returns:
            Lista de vulnerabilidades encontradas
        
        Blue Team: Assessment de segurança, identificação de riscos
        Red Team: Descoberta de vetores de ataque
        
        Vulnerabilidades verificadas:
        - .git directory exposure
        - .env file exposure
        - .DS_Store exposure
        - phpinfo() exposure
        - robots.txt com paths sensíveis
        - Backup files
        - Comentários HTML sensíveis
        - Server information disclosure
        
        Exemplo:
            scanner = WebScanner()
            vulns = scanner.check_basic_vulnerabilities("https://example.com")
            for vuln in vulns:
                print(f"[{vuln['severidade']}] {vuln['descricao']}")
        """
        issues = []
        base_url = url.rstrip('/')
        
        # Definir checks (path, description, check_function)
        checks: List[tuple] = [
            ('/.git/HEAD', 
             'Diretório .git exposto - pode vazar código fonte', 
             lambda r: r.status_code == 200 and b'ref:' in r.content),
            
            ('/robots.txt', 
             'robots.txt expõe caminhos sensíveis', 
             lambda r: r.status_code == 200 and any(x in r.text.lower() for x in ['admin', 'backup', 'private', 'secret'])),
            
            ('/.env', 
             'Arquivo .env exposto - pode conter credenciais', 
             lambda r: r.status_code == 200 and (b'DB_' in r.content or b'API_' in r.content or b'PASSWORD' in r.content)),
            
            ('/.DS_Store', 
             'Arquivo .DS_Store exposto - vaza estrutura de diretórios', 
             lambda r: r.status_code == 200),
            
            ('/phpinfo.php', 
             'phpinfo() exposto - vaza configuração do servidor', 
             lambda r: r.status_code == 200 and b'phpinfo()' in r.content),
            
            ('/info.php', 
             'info.php exposto - possivelmente phpinfo()', 
             lambda r: r.status_code == 200 and b'PHP' in r.content),
            
            ('/config.php', 
             'Arquivo config.php potencialmente acessível', 
             lambda r: r.status_code == 200),
            
            ('/config.php.bak', 
             'Backup de config.php exposto', 
             lambda r: r.status_code == 200),
            
            ('/backup.zip', 
             'Arquivo de backup ZIP exposto', 
             lambda r: r.status_code == 200 and r.headers.get('Content-Type', '').startswith('application')),
            
            ('/backup.sql', 
             'Backup SQL exposto - pode conter dados sensíveis', 
             lambda r: r.status_code == 200),
            
            ('/backup.tar.gz', 
             'Arquivo de backup compactado exposto', 
             lambda r: r.status_code == 200),
            
            ('/.git/config', 
             'Configuração Git exposta - pode vazar repositório remoto', 
             lambda r: r.status_code == 200 and b'[core]' in r.content),
        ]
        
        # Executar verificações
        for path, description, check_func in checks:
            try:
                response = requests.get(base_url + path, headers=self.headers, timeout=5, verify=False, allow_redirects=False)
                if check_func(response):
                    # Determinar severidade
                    if any(x in path.lower() for x in ['.env', '.git', 'backup.sql', 'phpinfo']):
                        severidade = 'CRÍTICA'
                    elif any(x in path.lower() for x in ['backup', 'config']):
                        severidade = 'Alta'
                    else:
                        severidade = 'Média'
                    
                    issues.append({
                        'tipo': 'Arquivo/Diretório Exposto',
                        'severidade': severidade,
                        'descricao': description,
                        'url': base_url + path,
                        'path': path
                    })
            except:
                pass
        
        # Verificar information disclosure em headers
        try:
            response = requests.get(url, headers=self.headers, timeout=10, verify=False)
            
            # Server header muito detalhado
            if 'Server' in response.headers:
                server = response.headers['Server']
                if len(server) > 20 or re.search(r'\d+\.\d+\.\d+', server):
                    issues.append({
                        'tipo': 'Information Disclosure',
                        'severidade': 'Baixa',
                        'descricao': f'Cabeçalho Server detalhado revela versão: {server}',
                        'url': url
                    })
            
            # X-Powered-By disclosure
            if 'X-Powered-By' in response.headers:
                issues.append({
                    'tipo': 'Information Disclosure',
                    'severidade': 'Baixa',
                    'descricao': f'Header X-Powered-By revela tecnologia: {response.headers["X-Powered-By"]}',
                    'url': url
                })
            
            # Comentários HTML sensíveis
            html_comments = re.findall(r'<!--(.+?)-->', response.text, re.DOTALL)
            sensitive_keywords = ['password', 'passwd', 'pwd', 'secret', 'key', 'token', 'api', 'debug', 'todo', 'fixme', 'hack']
            for comment in html_comments[:10]:  # Limitar a 10 comentários
                comment_lower = comment.lower()
                if any(keyword in comment_lower for keyword in sensitive_keywords):
                    issues.append({
                        'tipo': 'Comentário HTML Sensível',
                        'severidade': 'Média',
                        'descricao': f'Comentário HTML contém informações sensíveis: {comment[:100]}...',
                        'url': url
                    })
                    break  # Apenas reportar uma vez
            
            # Error messages disclosure
            error_patterns = [
                (r'Warning:.*in /.*\.php', 'PHP Warning com path disclosure'),
                (r'Fatal error:.*in /.*\.php', 'PHP Fatal Error com path disclosure'),
                (r'MySQL.*error', 'Erro MySQL exposto'),
                (r'PostgreSQL.*error', 'Erro PostgreSQL exposto'),
                (r'Microsoft OLE DB Provider', 'Erro ASP/MSSQL exposto'),
            ]
            
            for pattern, desc in error_patterns:
                if re.search(pattern, response.text, re.I):
                    issues.append({
                        'tipo': 'Error Message Disclosure',
                        'severidade': 'Média',
                        'descricao': desc,
                        'url': url
                    })
                    break
        except:
            pass
        
        return issues
    
    def escanear_diretorios(self, base_url: str, diretorios: List[str], verbose: bool = True) -> List[Dict]:
        """
        Escaneia lista de diretórios/arquivos
        
        Args:
            base_url: URL base do site
            diretorios: Lista de paths para testar
            verbose: Mostrar progresso em tempo real
        
        Returns:
            Lista de resultados para cada path testado
        
        Blue Team: Auditoria de exposição de diretórios
        Red Team: Enumeração web, descoberta de recursos
        
        Exemplo:
            scanner = WebScanner()
            dirs = ['admin', 'backup', 'config', '.git']
            results = scanner.escanear_diretorios("https://example.com", dirs)
            
            encontrados = [r for r in results if r['sucesso'] and r['status'] == 200]
            print(f"Encontrados: {len(encontrados)}")
        """
        if verbose:
            print(f"\n[*] Escaneando diretórios em: {base_url}")
            print(f"[*] Total de paths a testar: {len(diretorios)}\n")
        
        resultados = []
        
        for i, diretorio in enumerate(diretorios, 1):
            url = urljoin(base_url.rstrip('/') + '/', diretorio.lstrip('/'))
            
            if verbose:
                print(f"[{i}/{len(diretorios)}] Testando: {url}", end=" ")
            
            resultado = self.verificar_url(url)
            resultados.append(resultado)
            
            if resultado['sucesso']:
                if resultado['status'] == 200:
                    if verbose:
                        print(f"✓ [200 OK] - {resultado['tamanho']} bytes")
                elif resultado['status'] == 403:
                    if verbose:
                        print(f"⚠ [403 Forbidden]")
                elif resultado['status'] in [301, 302, 307, 308]:
                    if verbose:
                        print(f"↪ [{resultado['status']} Redirect]")
                else:
                    if verbose:
                        print(f"[{resultado['status']}]")
            else:
                if verbose:
                    print(f"✗ [Erro: {resultado['erro'][:50]}]")
        
        if verbose:
            print(f"\n[+] Escaneamento completo!")
            encontrados = sum(1 for r in resultados if r['sucesso'] and r['status'] == 200)
            print(f"[+] Recursos encontrados (200): {encontrados}/{len(diretorios)}")
        
        return resultados


# Função de teste
if __name__ == "__main__":
    print("""
╔═══════════════════════════════════════════════════════════════════════════╗
║                         WEB SCANNER MODULE TEST                           ║
╚═══════════════════════════════════════════════════════════════════════════╝
    """)
    
    scanner = WebScanner()
    test_url = "https://example.com"
    
    print(f"[TEST] Target: {test_url}\n")
    
    # Teste 1: Security Headers
    print("="*80)
    print("TEST 1: Security Headers")
    print("="*80)
    result = scanner.check_security_headers(test_url)
    if result['sucesso']:
        print(f"Risk Level: {result['risk_level']}")
        for header, data in result['headers'].items():
            status = "✓" if "❌" not in data['value'] else "✗"
            print(f"{status} {header}: {data['value'][:50]}")
    
    # Teste 2: Technology Detection
    print("\n" + "="*80)
    print("TEST 2: Technology Detection")
    print("="*80)
    techs = scanner.detect_technologies(test_url)
    for tech in techs:
        print(f"  • {tech}")
    
    # Teste 3: Basic Vulnerabilities
    print("\n" + "="*80)
    print("TEST 3: Basic Vulnerabilities")
    print("="*80)
    vulns = scanner.check_basic_vulnerabilities(test_url)
    if vulns:
        for vuln in vulns:
            print(f"[{vuln['severidade']}] {vuln['descricao']}")
    else:
        print("✓ Nenhuma vulnerabilidade básica detectada")
    
    print("\n[+] Testes concluídos!")
