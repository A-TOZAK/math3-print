import os
import re

def apply_16pt(start_unit=1, end_unit=5):
    base_dir = "/Users/tozakiakihiro/神教材製作所/04 AI作成問題集/プロトタイプ/3年生_拡張版"
    
    units = [f"{i:02d}" for i in range(start_unit, end_unit + 1)]
    
    count = 0
    
    dir_list = sorted(os.listdir(base_dir))
    
    font_setup = r"""
% フォントサイズ16pt対応
\usepackage{luatexja-fontspec}
\AtBeginDocument{\fontsize{16pt}{24pt}\selectfont}
"""

    margin_regex = re.compile(r'\\usepackage\[.*?\]\{geometry\}')
    # New margins: 10mm (reduced from ~15-18mm to allow more text space)
    new_margin = r'\\usepackage[top=10mm, bottom=10mm, left=10mm, right=10mm]{geometry}'
    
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
                        
                    # 1. Update Geometry (Margins)
                    if margin_regex.search(content):
                        content = margin_regex.sub(new_margin, content)
                    else:
                        print(f"Warning: geometry package not found in {filename}")
                        
                    # 2. Inject Font Size setting
                    # We inject it before \begin{document} if not already present
                    if "fontsize{16pt}" not in content:
                        # Find a good place to insert. After \usepackage{luatexja-fontspec} is ideal
                        # But some files might have it differently.
                        # Let's insert before \begin{document}
                        # We use \AtBeginDocument ensures it runs.
                        # However, we need to make sure we don't duplicate luatexja-fontspec if it exists.
                        
                        # Simpler approach: Just insert our setup block before \begin{document}
                        # We remove \usepackage{luatexja-fontspec} from our block if it's already in the file?
                        # Actually, re-importing package usually errors or is ignored. Safe to avoid doubling.
                        
                        insert_text = r"\AtBeginDocument{\fontsize{16pt}{24pt}\selectfont}" + "\n"
                        
                        if r"\begin{document}" in content:
                            content = content.replace(r"\begin{document}", insert_text + r"\begin{document}")
                            count += 1
                        else:
                            print(f"Warning: begin{document} not found in {filename}")
                            
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                        
    print(f"Applied 16pt settings to {count} files.")

if __name__ == "__main__":
    apply_16pt()
