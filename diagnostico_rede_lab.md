# 🔍 Diagnóstico de Rede - Laboratório

## Problema Atual
Kali não consegue pingar o Metasploitable (`10.152.152.20`)
Erro: "Destination Host Unreachable" / "No route to host"

---

## ✅ Checklist de Verificação

### 1. Verificar Configuração de Rede no VirtualBox

**TODAS as VMs devem estar DESLIGADAS para fazer essas alterações!**

#### Metasploitable:
- [ ] Configurações → Rede → Adaptador 1
- [ ] Conectado a: **Rede Interna**
- [ ] Nome: **labnet** (exatamente esse nome, minúsculas)
- [ ] Modo Promíscuo: Recusar

#### Kali:
- [ ] Configurações → Rede → Adaptador 1
- [ ] Conectado a: **Rede Interna** 
- [ ] Nome: **labnet** (mesmo nome!)
- [ ] Modo Promíscuo: Recusar
- [ ] **OU** se quiser manter Whonix no Adaptador 1, configure Adaptador 2 com labnet

#### Security Onion:
- [ ] Configurações → Rede → Adaptador 1: NAT
- [ ] Configurações → Rede → Adaptador 2
- [ ] Conectado a: **Rede Interna**
- [ ] Nome: **labnet**
- [ ] Modo Promíscuo: **Permitir Tudo**

---

## 🧪 Testes Após Configuração

### No Metasploitable:

```bash
# 1. Configurar IP
sudo ifconfig eth0 10.152.152.20 netmask 255.255.255.0 up

# 2. Verificar
ifconfig eth0

# 3. Verificar rota
route -n

# 4. Tentar pingar o Kali
ping 10.152.152.11
```

### No Kali:

```bash
# 1. Ver interfaces disponíveis
ip addr show

# 2. Se tiver eth1 (labnet), configurar:
sudo ip addr add 10.152.152.11/24 dev eth1
sudo ip link set eth1 up

# 3. OU se só tiver eth0, configurar:
sudo ip addr add 10.152.152.11/24 dev eth0
sudo ip link set eth0 up

# 4. Verificar rota
ip route

# 5. Tentar pingar o Metasploitable
ping 10.152.152.20
```

---

## 🔧 Solução Alternativa: Simplificar a Rede

Se continuar não funcionando, simplifique:

### Opção 1: Usar Bridge em Todas as VMs

1. Desligue todas as VMs
2. Configure TODAS para usar **Placa em modo Bridge**
3. Elas pegarão IP do seu roteador (ex: 192.168.1.x)
4. Use `ip addr` para descobrir os IPs
5. Teste ping entre elas

### Opção 2: Usar NAT Network

1. No VirtualBox, vá em **Arquivo → Preferências → Rede**
2. Crie uma **Rede NAT** chamada "LabNetwork"
3. Configure todas as VMs para usar **Rede NAT: LabNetwork**
4. Ligue as VMs e elas pegarão IP automaticamente (10.0.2.x)

---

## 📊 Comandos de Diagnóstico

Execute em cada VM e me envie os resultados:

### Metasploitable:
```bash
ifconfig -a
route -n
arp -a
```

### Kali:
```bash
ip addr show
ip route
ip link show
```

### Security Onion:
```bash
ip addr show
ip route
```

---

## ⚠️ Problema Comum: Firewall

Se o ping ainda não funcionar, desabilite temporariamente o firewall:

### No Metasploitable:
```bash
sudo iptables -F
sudo iptables -P INPUT ACCEPT
sudo iptables -P FORWARD ACCEPT
sudo iptables -P OUTPUT ACCEPT
```

### No Kali:
```bash
sudo iptables -F
```

---

## 🎯 Teste Final

Quando tudo estiver configurado:

1. Metasploitable: `ping 10.152.152.11` (deve funcionar)
2. Kali: `ping 10.152.152.20` (deve funcionar)
3. Kali: `nmap -Pn -sV 10.152.152.20` (deve mostrar portas abertas)
4. Security Onion: Verificar alertas após 2-3 minutos
