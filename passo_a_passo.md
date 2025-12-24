whois alvo.com
nslookup alvo.com
dig alvo.com
theHarvester -d {alvo} -b crtsh,dnsdumpster,hackertarget
sublist3r -d {alvo}
nuclei -u 
wfuzz -u alvo.com/fuzz -w /usr/share/wordlists/rockyou.txt