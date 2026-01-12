import os
import re

def fix_overflow_unit03_aggressive():
    target_dir = "/Users/tozakiakihiro/神教材製作所/04 AI作成問題集/プロトタイプ/3年生_拡張版/03_たし算とひき算の筆算/src"
    
    if not os.path.exists(target_dir):
        print("Directory not found")
        return

    # 1. Update font leading just in case it wasn't valid or I want to be sure
    old_font_pat = r"\\fontsize\{16pt\}\{24pt\}"
    new_font = r"\\fontsize{16pt}{19pt}"
    
    # 2. Reduce vspace
    # Pattern to find \vspace{Xmm}
    vspace_pat = re.compile(r'\\vspace\{(\d+)mm\}')
    
    count = 0
    
    for filename in os.listdir(target_dir):
        if filename.endswith(".tex"):
            filepath = os.path.join(target_dir, filename)
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Apply font change if not already done (regex for safety)
            content = re.sub(old_font_pat, new_font, content)
            
            # Function to halve the vspace
            def halve_vspace(match):
                val = int(match.group(1))
                new_val = max(1, val // 2) # Halve it, min 1mm
                return f"\\vspace{{{new_val}mm}}"
            
            new_content = vspace_pat.sub(halve_vspace, content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Aggressively fixed spacing in {filename}")
                count += 1
                
    print(f"Applied aggressive spacing fix to {count} files in Unit 03.")

if __name__ == "__main__":
    fix_overflow_unit03_aggressive()
