# 🔧 Solução Final - Security Onion Não Acessível

## Problema Identificado

O Security Onion está com os serviços rodando, mas a interface web não está acessível de nenhum IP:
- ✅ Ping funciona (`10.152.152.11` e `10.0.2.15`)
- ❌ Porta 443 não responde em nenhum IP
- ✅ Containers estão rodando (`so-status` mostra tudo "Up")

## 🎯 Solução: Reiniciar Containers Web

No **Security Onion**, execute:

```bash
# Reiniciar containers de interface web
sudo docker restart so-nginx so-soc so-kratos

# Aguardar 30 segundos
sleep 30

# Verificar se estão rodando
sudo docker ps | grep -E "so-nginx|so-soc|so-kratos"

# Verificar porta 443 novamente
sudo netstat -tlnp | grep 443
```

---

## 🔍 Se Ainda Não Funcionar: Verificar Logs

```bash
# Ver logs do nginx
sudo docker logs so-nginx --tail 50

# Ver logs do SOC
sudo docker logs so-soc --tail 50

# Ver se há erros
sudo docker logs so-nginx 2>&1 | grep -i error
```

---

## 🚀 Solução Alternativa: Reconfigurar Interface de Gerenciamento

O Security Onion pode estar configurado para escutar apenas em uma interface específica.

```bash
# Ver configuração atual
sudo cat /opt/so/saltstack/local/pillar/global.sls | grep -i interface

# Reconfigurar (se necessário)
sudo so-allow
```

Quando executar `sudo so-allow`, escolha:
- **a** (analyst) 
- Digite o IP do Kali: `10.0.2.19`

---

## ✅ Teste Final

Do **Kali**:

```bash
# Testar conexão
telnet 10.0.2.15 443

# Se conectar, testar web
curl -k https://10.0.2.15

# Abrir navegador
firefox https://10.0.2.15
```

---

## 🔄 Se Nada Funcionar: Reverter para Configuração Original

A configuração mais estável é voltar para **Rede Interna "labnet"**:

### 1. Desligue todas as VMs

### 2. Configure no VirtualBox:

**Kali:**
- Adaptador 1: Rede Interna "labnet"
- Adaptador 2: NAT (para internet)

**Metasploitable:**
- Adaptador 1: Rede Interna "labnet"

**Security Onion:**
- Adaptador 1: NAT (internet)
- Adaptador 2: Rede Interna "labnet" + Modo Promíscuo: Permitir Tudo

### 3. Configure IPs Estáticos:

**Kali (eth0):**
```bash
sudo ip addr add 10.152.152.1/24 dev eth0
sudo ip link set eth0 up
```

**Metasploitable (eth0):**
```bash
sudo ifconfig eth0 10.152.152.20 netmask 255.255.255.0 up
```

**Security Onion (enp0s8):**
```bash
sudo ip addr add 10.152.152.9/24 dev enp0s8
sudo ip link set enp0s8 up
sudo salt-call state.highstate
```

### 4. Teste:

```bash
# Do Kali
ping 10.152.152.9
ping 10.152.152.20
firefox https://10.152.152.9
```

---

## 📊 Resumo das Opções

| Opção | Tempo | Dificuldade | Recomendação |
|-------|-------|-------------|--------------|
| Reiniciar containers | 2 min | Fácil | ⭐ Tente primeiro |
| Executar `so-allow` | 5 min | Fácil | ⭐⭐ Se containers não resolver |
| Reverter para Rede Interna | 40 min | Média | ⭐⭐⭐ Solução definitiva |
