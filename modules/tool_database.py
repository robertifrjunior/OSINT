#!/usr/bin/env python3
"""
Tool Database Module
Manages the comprehensive database of pentest tools
"""

import json
import os
from typing import List, Dict, Optional

class ToolDatabase:
    def __init__(self, db_path: str = "data/tools_database.json"):
        self.db_path = db_path
        self.tools = self._load_database()
    
    def _load_database(self) -> Dict:
        """Load tools database from JSON file"""
        try:
            with open(self.db_path, 'r') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"[-] Database file not found: {self.db_path}")
            return {}
        except json.JSONDecodeError:
            print(f"[-] Invalid JSON in database file")
            return {}
    
    def get_all_categories(self) -> List[str]:
        """Get list of all tool categories"""
        return list(self.tools.keys())
    
    def get_tools_by_category(self, category: str) -> List[Dict]:
        """Get all tools in a specific category"""
        return self.tools.get(category, [])
    
    def search_tool(self, tool_name: str) -> Optional[Dict]:
        """Search for a specific tool by name"""
        for category, tools in self.tools.items():
            for tool in tools:
                if tool['name'].lower() == tool_name.lower():
                    return tool
        return None
    
    def filter_tools(self, team: Optional[str] = None, 
                    os: Optional[str] = None, 
                    cost: Optional[str] = None,
                    category: Optional[str] = None) -> List[Dict]:
        """
        Filter tools by criteria
        
        Args:
            team: 'red', 'blue', or 'both'
            os: 'kali', 'blackarch', 'linux'
            cost: 'free' or 'paid'
            category: specific category name
        """
        results = []
        
        categories = [category] if category else self.tools.keys()
        
        for cat in categories:
            for tool in self.tools.get(cat, []):
                # Filter by team
                if team and tool['team'] != team and tool['team'] != 'both':
                    continue
                
                # Filter by OS
                if os and os not in tool['os']:
                    continue
                
                # Filter by cost
                if cost and tool['cost'] != cost:
                    continue
                
                results.append({
                    'category': cat,
                    **tool
                })
        
        return results
    
    def get_tool_commands(self, tool_name: str) -> List[Dict]:
        """Get all commands for a specific tool"""
        tool = self.search_tool(tool_name)
        if tool:
            return tool.get('commands', [])
        return []
    
    def get_installation_cmd(self, tool_name: str, os_type: str) -> Optional[str]:
        """Get installation command for a tool on specific OS"""
        tool = self.search_tool(tool_name)
        if tool and 'installation' in tool:
            return tool['installation'].get(os_type)
        return None
    
    def check_tool_installed(self, tool_name: str) -> bool:
        """Check if a tool is installed on the system"""
        import subprocess
        try:
            subprocess.run(['which', tool_name.lower()], 
                         capture_output=True, 
                         check=True)
            return True
        except subprocess.CalledProcessError:
            return False
    
    def get_tool_stats(self) -> Dict:
        """Get statistics about the tool database"""
        total_tools = sum(len(tools) for tools in self.tools.values())
        red_team = len(self.filter_tools(team='red'))
        blue_team = len(self.filter_tools(team='blue'))
        both_team = len(self.filter_tools(team='both'))
        free_tools = len(self.filter_tools(cost='free'))
        
        return {
            'total_tools': total_tools,
            'categories': len(self.tools),
            'red_team': red_team,
            'blue_team': blue_team,
            'both_team': both_team,
            'free_tools': free_tools,
            'paid_tools': total_tools - free_tools
        }
    
    def display_tool_info(self, tool_name: str):
        """Display detailed information about a tool"""
        tool = self.search_tool(tool_name)
        if not tool:
            print(f"[-] Tool '{tool_name}' not found in database")
            return
        
        print("\n" + "="*80)
        print(f"TOOL: {tool['name']}")
        print("="*80)
        print(f"Category:    {tool['category']}")
        print(f"Team:        {tool['team'].upper()}")
        print(f"OS Support:  {', '.join(tool['os'])}")
        print(f"Cost:        {tool['cost'].upper()}")
        print(f"License:     {tool['license']}")
        print(f"\nDescription: {tool['description']}")
        print(f"\nUse Cases:")
        for use_case in tool['use_cases']:
            print(f"  • {use_case.replace('_', ' ').title()}")
        
        print(f"\nInstallation:")
        for os_type, cmd in tool.get('installation', {}).items():
            print(f"  [{os_type}] {cmd}")
        
        print(f"\nCommands:")
        for i, cmd in enumerate(tool.get('commands', []), 1):
            print(f"\n  {i}. {cmd['name']}")
            print(f"     {cmd['description']}")
            print(f"     Command: {cmd['command']}")
            if 'flags' in cmd:
                print(f"     Flags:")
                for flag, desc in cmd['flags'].items():
                    print(f"       {flag}: {desc}")
            print(f"     Example: {cmd['example']}")
        
        print("="*80 + "\n")


# Quick test
if __name__ == "__main__":
    db = ToolDatabase()
    
    # Show stats
    stats = db.get_tool_stats()
    print("\n=== Tool Database Statistics ===")
    for key, value in stats.items():
        print(f"{key.replace('_', ' ').title()}: {value}")
    
    # Test search
    print("\n=== Testing Tool Search ===")
    db.display_tool_info("nmap")
