#!/usr/bin/env python3
"""
Blue Team Module
Defensive security operations and workflows
"""

import subprocess
import os
from typing import Dict, List
from modules.tool_database import ToolDatabase


class BlueTeamOps:
    def __init__(self):
        self.db = ToolDatabase()
        self.phases = {
            "1": "Asset Discovery",
            "2": "Vulnerability Assessment",
            "3": "Security Auditing",
            "4": "Network Monitoring"
        }
    
    def show_menu(self):
        """Display Blue Team main menu"""
        print("\n" + "="*80)
        print("🔵 BLUE TEAM OPERATIONS")
        print("="*80)
        print("1. Asset Discovery & Inventory")
        print("2. Vulnerability Assessment")
        print("3. Security Auditing")
        print("4. Network Monitoring")
        print("5. Search All Blue Team Tools")
        print("6. Back to Main Menu")
        print("="*80)
    
    def asset_discovery(self, target: str):
        """Asset Discovery workflow"""
        print("\n" + "="*80)
        print(f"📋 ASSET DISCOVERY - Target: {target}")
        print("="*80)
        
        print("\n1. Network Discovery")
        print("   Recommended: nmap -sn (ping sweep)")
        print("\n2. Port Scanning")
        print("   Recommended: nmap -sV -sC")
        print("\n3. Service Enumeration")
        print("   Recommended: nmap with NSE scripts")
        
        choice = input("\n[?] Select operation (1-3) or 's' to skip: ").strip()
        
        if choice == "1":
            cmd = f"nmap -sn {target}"
            self._execute_with_confirmation(cmd, "Network Discovery")
        elif choice == "2":
            cmd = f"nmap -sV -sC {target}"
            self._execute_with_confirmation(cmd, "Port Scanning")
        elif choice == "3":
            cmd = f"nmap -sV --script=banner {target}"
            self._execute_with_confirmation(cmd, "Service Enumeration")
    
    def vulnerability_assessment(self, target: str):
        """Vulnerability Assessment workflow"""
        print("\n" + "="*80)
        print(f"🔍 VULNERABILITY ASSESSMENT - Target: {target}")
        print("="*80)
        
        print("\n1. Automated Scanning")
        print("   Tools: OpenVAS, Nikto, Nuclei")
        print("\n2. Web Application Scanning")
        print("   Tools: OWASP ZAP, Nikto")
        print("\n3. Network Vulnerability Scan")
        print("   Tools: Nmap NSE vuln scripts")
        
        choice = input("\n[?] Select scan type (1-3) or 's' to skip: ").strip()
        
        if choice == "1":
            print("\n[!] OpenVAS requires GUI - access at https://localhost:9392")
            print("[!] Starting Nikto scan instead...")
            cmd = f"nikto -h http://{target}"
            self._execute_with_confirmation(cmd, "Nikto Web Scan")
        elif choice == "2":
            cmd = f"nikto -h http://{target}"
            self._execute_with_confirmation(cmd, "Nikto")
        elif choice == "3":
            cmd = f"nmap --script vuln {target}"
            self._execute_with_confirmation(cmd, "Nmap Vulnerability Scan")
    
    def security_auditing(self):
        """Security Auditing workflow"""
        print("\n" + "="*80)
        print("🛡️  SECURITY AUDITING")
        print("="*80)
        
        print("\n1. System Hardening Check (Lynis)")
        print("2. Configuration Audit")
        print("3. Compliance Scanning")
        
        print("\n[!] Security auditing tools:")
        print("    - Lynis: System hardening and compliance")
        print("    - OpenSCAP: Security compliance")
        print("    - CIS-CAT: CIS Benchmarks")
        
        choice = input("\n[?] Run Lynis audit? (y/n): ").strip().lower()
        if choice == 'y':
            cmd = "sudo lynis audit system"
            self._execute_with_confirmation(cmd, "Lynis System Audit")
    
    def network_monitoring(self):
        """Network Monitoring tools"""
        print("\n" + "="*80)
        print("📡 NETWORK MONITORING")
        print("="*80)
        
        print("\n1. Packet Capture (tcpdump)")
        print("2. Network Analysis (Wireshark)")
        print("3. Traffic Monitoring (iftop)")
        
        print("\n[!] Network monitoring tools:")
        print("    - tcpdump: Command-line packet analyzer")
        print("    - Wireshark: GUI network protocol analyzer")
        print("    - iftop: Bandwidth monitoring")
        print("    - Zeek (Bro): Network security monitor")
        
        choice = input("\n[?] Start packet capture with tcpdump? (y/n): ").strip().lower()
        if choice == 'y':
            interface = input("[?] Network interface (e.g., eth0, wlan0): ").strip()
            cmd = f"sudo tcpdump -i {interface} -w capture.pcap"
            print(f"\n[!] Command: {cmd}")
            print("[!] Press Ctrl+C to stop capture")
            print("[!] Output will be saved to capture.pcap")
            
            confirm = input("\n[?] Execute? (y/n): ").strip().lower()
            if confirm == 'y':
                try:
                    subprocess.run(cmd, shell=True)
                except KeyboardInterrupt:
                    print("\n[!] Capture stopped")
    
    def _execute_with_confirmation(self, command: str, tool_name: str):
        """Execute command with user confirmation"""
        print(f"\n[+] Generated command:")
        print(f"    {command}")
        
        confirm = input(f"\n[?] Execute {tool_name}? (y/n): ").strip().lower()
        if confirm == 'y':
            print(f"\n[*] Executing {tool_name}...")
            print("-" * 80)
            try:
                env = os.environ.copy()
                local_bin = os.path.abspath("./bin")
                env["PATH"] = f"{local_bin}:{env.get('PATH', '')}"
                
                subprocess.run(command, shell=True, env=env)
            except KeyboardInterrupt:
                print("\n[!] Execution interrupted")
            except Exception as e:
                print(f"\n[-] Error: {e}")
            print("-" * 80)
        else:
            print("[!] Skipped")
    
    def show_all_tools(self):
        """Display all Blue Team tools"""
        tools = self.db.filter_tools(team='blue')
        tools_both = self.db.filter_tools(team='both')
        all_tools = tools + tools_both
        
        print(f"\n{'='*80}")
        print("BLUE TEAM TOOLS")
        print(f"{'='*80}")
        
        for i, tool in enumerate(all_tools, 1):
            cost_icon = "💰" if tool['cost'] == 'paid' else "🆓"
            os_list = ", ".join(tool['os'])
            print(f"{i}. {tool['name']} {cost_icon}")
            print(f"   {tool['description']}")
            print(f"   Category: {tool['category']} | OS: {os_list}")
            print()
        
        choice = input("[?] Select tool for details (number) or Enter to go back: ").strip()
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(all_tools):
                self.db.display_tool_info(all_tools[idx]['name'])
                input("\nPress Enter to continue...")


if __name__ == "__main__":
    blue_team = BlueTeamOps()
    blue_team.show_menu()
