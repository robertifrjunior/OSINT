# 🚀 GUIA FINAL: Boot Limpo e Rápido

## 1. Remover Resquícios ZSH (Arquivos encontrados)

Os arquivos `.zcompdump-Central-InfoSec...` aparecem porque o seu hostname (nome da máquina) era "Central-InfoSec" quando o ZSH foi iniciado.

**Execute para limpar:**

```bash
# 1. Remover os arquivos de cache antigos
rm /home/rick/.zcompdump-Central-InfoSec*

# 2. Garantir que o hostname está correto (deve retornar kali-hacker ou o que você escolheu)
hostname

# 3. Se o hostname ainda for Central-InfoSec, corrija definitivamente:
sudo hostnamectl set-hostname kali-hacker
sudo sed -i 's/Central-InfoSec/kali-hacker/g' /etc/hosts
```

---

## 2. Remover Tema de Boot (Plymouth) do InfoSec

Se "na inicialização" (antes do login) ainda aparece o logo do InfoSec, é porque o tema do **Plymouth** foi alterado. Vamos restaurar o original do Kali.

**Execute:**

```bash
# 1. Listar temas disponíveis
sudo plymouth-set-default-theme -l

# 2. Definir o tema original do Kali (geralmente 'kali-themes' ou apenas 'kali')
sudo plymouth-set-default-theme -R kali

# 3. Atualizar o initramfs (Isso é OBRIGATÓRIO para aplicar a mudança no boot)
sudo update-initramfs -u
```

*Nota: Se `kali` não aparecer na lista, tente `kali-logo` ou `bgrt`.*

---

## 3. Otimizar Tempo de Boot (Resolver lentidão de 2min)

Um boot de 2 minutos no Kali geralmente é causado por serviços de rede esperando conexão ou falhando. Vamos descobrir o vilão.

### Passo A: Diagnóstico

Execute este comando para ver exatamente quem está demorando:

```bash
systemd-analyze blame | head -10
```

### Passo B: Soluções Comuns para Boot Lento

O vilão mais comum é o `NetworkManager-wait-online.service`. Ele fica esperando a internet conectar antes de liberar o boot.

**Se ele aparecer no topo da lista acima, desative-o:**

```bash
sudo systemctl disable NetworkManager-wait-online.service
```

**Outros serviços que podem ser desativados com segurança (se não usar):**

```bash
# Serviço de impressão (se não usa impressora)
sudo systemctl disable cups

# Serviço de Bluetooth (se não usa bluetooth)
sudo systemctl disable bluetooth
```

### Passo C: Verificar erros críticos no boot

Se não for apenas demora de serviço, pode ser erro de driver ou disco. Veja os erros graves:

```bash
journalctl -p 3 -xb
```

---

## 📝 Resumo dos Comandos para Copiar e Colar

Aqui está um bloco único para fazer tudo (Limpar ZSH + Arrumar Plymouth + Desativar espera de rede):

```bash
echo "🧹 Limpando cache ZSH..." && \
rm -f /home/rick/.zcompdump-Central-InfoSec* && \
echo "🎨 Restaurando tema de boot do Kali..." && \
sudo plymouth-set-default-theme -R kali && \
sudo update-initramfs -u && \
echo "🚀 Otimizando boot (removendo espera de rede)..." && \
sudo systemctl disable NetworkManager-wait-online.service && \
echo "✅ Concluído! Reinicie para testar."
```
