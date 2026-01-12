import os
import re

def fix_files(start_unit=6, end_unit=18):
    base_dir = "/Users/tozakiakihiro/神教材製作所/04 AI作成問題集/プロトタイプ/3年生_拡張版"
    
    # Unit numbers are formatted as 01, 02, etc.
    units = [f"{i:02d}" for i in range(start_unit, end_unit + 1)]
    
    # Regex to find \vspace without preceding blank line
    # We want to replace it with a double newline to ensure paragraph break
    vspace_pattern = re.compile(r'([^\n])\n\s*\\vspace')
    
    count = 0
    
    dir_list = os.listdir(base_dir)
    dir_list.sort()
    
    for item in dir_list:
        if not os.path.isdir(os.path.join(base_dir, item)):
            continue
            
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
                        
                    # Fix: Insert blank line before \vspace if missing
                    # The pattern captures the character before the newline.
                    # We replace "char\n\vspace" with "char\n\n\vspace"
                    new_content, n_subs = vspace_pattern.subn(r'\1\n\n\\vspace', content)
                    
                    if n_subs > 0:
                        with open(filepath, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                        print(f"Fixed {n_subs} issues in: {item}/src/{filename}")
                        count += 1
                        
    print(f"Total files fixed: {count}")

if __name__ == "__main__":
    fix_files()
