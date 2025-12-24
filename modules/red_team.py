#!/usr/bin/env python3
"""
Red Team Module
Offensive security operations and workflows
"""

import subprocess
import os
from typing import Dict, List, Optional
from modules.tool_database import ToolDatabase


class RedTeamOps:
    def __init__(self):
        self.db = ToolDatabase()
        self.phases = {
            "1": "Reconnaissance",
            "2": "Scanning & Enumeration",
            "3": "Vulnerability Analysis",
            "4": "Exploitation",
            "5": "Post-Exploitation"
        }
    
    def show_menu(self):
        """Display Red Team main menu"""
        print("\n" + "="*80)
        print("🔴 RED TEAM OPERATIONS")
        print("="*80)
        print("1. Guided Pentest Workflow")
        print("2. Reconnaissance Tools")
        print("3. Scanning Tools")
        print("4. Exploitation Tools")
        print("5. Post-Exploitation Tools")
        print("6. Search All Red Team Tools")
        print("7. Back to Main Menu")
        print("="*80)
    
    def guided_workflow(self, target: str):
        """Execute guided pentest workflow"""
        print("\n" + "="*80)
        print(f"🎯 GUIDED PENTEST WORKFLOW - Target: {target}")
        print("="*80)
        
        for phase_num, phase_name in self.phases.items():
            print(f"\n{'='*80}")
            print(f"PHASE {phase_num}: {phase_name.upper()}")
            print(f"{'='*80}")
            
            if phase_num == "1":
                self._phase_reconnaissance(target)
            elif phase_num == "2":
                self._phase_scanning(target)
            elif phase_num == "3":
                self._phase_vulnerability_analysis(target)
            elif phase_num == "4":
                self._phase_exploitation(target)
            elif phase_num == "5":
                self._phase_post_exploitation(target)
            
            cont = input("\n[?] Continue to next phase? (y/n): ").strip().lower()
            if cont != 'y':
                break
    
    def _phase_reconnaissance(self, target: str):
        """Phase 1: Reconnaissance"""
        print("\n📡 Reconnaissance Phase")
        print("\nRecommended Tools:")
        print("1. theHarvester - OSINT gathering")
        print("2. Sublist3r - Subdomain enumeration")
        print("3. Amass - Attack surface mapping")
        print("4. Google Dorks - Public information")
        
        choice = input("\n[?] Select tool to run (1-4) or 's' to skip: ").strip()
        
        if choice == "1":
            cmd = f"theHarvester -d {target} -b all -l 500"
            self._execute_with_confirmation(cmd, "theHarvester")
        elif choice == "2":
            cmd = f"sublist3r -d {target}"
            self._execute_with_confirmation(cmd, "Sublist3r")
        elif choice == "3":
            cmd = f"amass enum -d {target}"
            self._execute_with_confirmation(cmd, "Amass")
    
    def _phase_scanning(self, target: str):
        """Phase 2: Scanning & Enumeration"""
        print("\n🔍 Scanning & Enumeration Phase")
        print("\nRecommended Tools:")
        print("1. Nmap - Port scanning")
        print("2. Masscan - Fast scanning")
        print("3. Gobuster - Directory brute force")
        print("4. ffuf - Web fuzzing")
        
        choice = input("\n[?] Select tool to run (1-4) or 's' to skip: ").strip()
        
        if choice == "1":
            cmd = f"nmap -sV -sC {target}"
            self._execute_with_confirmation(cmd, "Nmap")
        elif choice == "2":
            cmd = f"masscan {target} -p80,443,22,21 --rate=1000"
            self._execute_with_confirmation(cmd, "Masscan")
        elif choice == "3":
            cmd = f"gobuster dir -u http://{target} -w /usr/share/wordlists/dirb/common.txt"
            self._execute_with_confirmation(cmd, "Gobuster")
    
    def _phase_vulnerability_analysis(self, target: str):
        """Phase 3: Vulnerability Analysis"""
        print("\n🔬 Vulnerability Analysis Phase")
        print("\nRecommended Tools:")
        print("1. Nikto - Web server scanner")
        print("2. Nuclei - CVE scanner")
        print("3. Nmap NSE - Vulnerability scripts")
        
        choice = input("\n[?] Select tool to run (1-3) or 's' to skip: ").strip()
        
        if choice == "1":
            cmd = f"nikto -h http://{target}"
            self._execute_with_confirmation(cmd, "Nikto")
        elif choice == "2":
            cmd = f"nuclei -u http://{target}"
            self._execute_with_confirmation(cmd, "Nuclei")
        elif choice == "3":
            cmd = f"nmap --script vuln {target}"
            self._execute_with_confirmation(cmd, "Nmap Vuln Scan")
    
    def _phase_exploitation(self, target: str):
        """Phase 4: Exploitation"""
        print("\n💥 Exploitation Phase")
        print("\n⚠️  WARNING: Only use on authorized targets!")
        print("\nCommon Exploitation Tools:")
        print("1. SQLMap - SQL injection")
        print("2. Metasploit - Exploitation framework")
        print("3. Commix - Command injection")
        
        print("\n[!] Manual exploitation recommended at this stage")
        print("[!] Refer to vulnerability findings from previous phase")
    
    def _phase_post_exploitation(self, target: str):
        """Phase 5: Post-Exploitation"""
        print("\n🎯 Post-Exploitation Phase")
        print("\nPrivilege Escalation Tools:")
        print("1. LinPEAS - Linux privilege escalation")
        print("2. WinPEAS - Windows privilege escalation")
        print("3. Linux Exploit Suggester")
        
        print("\n[!] These tools should be run on compromised systems")
        print("[!] Ensure you have proper authorization")
    
    def _execute_with_confirmation(self, command: str, tool_name: str):
        """Execute command with user confirmation"""
        print(f"\n[+] Generated command:")
        print(f"    {command}")
        
        confirm = input(f"\n[?] Execute {tool_name}? (y/n): ").strip().lower()
        if confirm == 'y':
            print(f"\n[*] Executing {tool_name}...")
            print("-" * 80)
            try:
                # Set up environment for local binaries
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
    
    def show_recon_tools(self):
        """Display reconnaissance tools"""
        tools = self.db.get_tools_by_category("reconnaissance")
        self._display_tool_list(tools, "Reconnaissance")
    
    def show_scanning_tools(self):
        """Display scanning tools"""
        tools = self.db.get_tools_by_category("scanning")
        self._display_tool_list(tools, "Scanning")
    
    def show_exploitation_tools(self):
        """Display exploitation tools"""
        tools = self.db.get_tools_by_category("exploitation")
        self._display_tool_list(tools, "Exploitation")
    
    def _display_tool_list(self, tools: List[Dict], category: str):
        """Display a list of tools"""
        print(f"\n{'='*80}")
        print(f"{category.upper()} TOOLS")
        print(f"{'='*80}")
        
        for i, tool in enumerate(tools, 1):
            cost_icon = "💰" if tool['cost'] == 'paid' else "🆓"
            os_list = ", ".join(tool['os'])
            print(f"{i}. {tool['name']} {cost_icon}")
            print(f"   {tool['description']}")
            print(f"   OS: {os_list} | Cost: {tool['cost']}")
            print()
        
        choice = input("[?] Select tool for details (number) or Enter to go back: ").strip()
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(tools):
                self.db.display_tool_info(tools[idx]['name'])
                input("\nPress Enter to continue...")


if __name__ == "__main__":
    red_team = RedTeamOps()
    red_team.show_menu()
