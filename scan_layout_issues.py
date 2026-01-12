import os
import re

def scan_files(start_unit=6, end_unit=18):
    base_dir = "/Users/tozakiakihiro/神教材製作所/04 AI作成問題集/プロトタイプ/3年生_拡張版"
    
    # Unit numbers are formatted as 01, 02, etc.
    units = [f"{i:02d}" for i in range(start_unit, end_unit + 1)]
    
    # Regex to find \vspace without preceding blank line
    # Looking for: Any character (non-newline) followed immediately by \vspace
    # We want to match cases where there is NO blank line before \vspace
    vspace_pattern = re.compile(r'([^\n])\n\s*\\vspace', re.MULTILINE)
    
    files_to_fix = []
    
    dir_list = os.listdir(base_dir)
    dir_list.sort()
    
    for item in dir_list:
        if not os.path.isdir(os.path.join(base_dir, item)):
            continue
            
        # Check if item name starts with a unit number we care about
        match = re.match(r'(\d{2})_', item)
        if match and match.group(1) in units:
            unit_dir = os.path.join(base_dir, item, "src")
            if not os.path.exists(unit_dir):
                continue
                
            for filename in os.listdir(unit_dir):
                if filename.endswith(".tex"):
                    filepath = os.path.join(unit_dir, filename)
                    with open(filepath, 'r', encoding='utf-8') as f:
                        content = f.read()
                        
                        if vspace_pattern.search(content):
                            files_to_fix.append(filepath)
                            print(f"Found issue in: {item}/src/{filename}")
                            
    return files_to_fix

if __name__ == "__main__":
    scan_files()
