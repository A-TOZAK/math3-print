import os
import re

def fix_overflow_unit03_extreme():
    target_dir = "/Users/tozakiakihiro/神教材製作所/04 AI作成問題集/プロトタイプ/3年生_拡張版/03_たし算とひき算の筆算/src"
    
    if not os.path.exists(target_dir):
        print("Directory not found")
        return

    # 1. Update margin to 5mm
    old_margin = r"\\usepackage\[top=10mm, bottom=10mm, left=10mm, right=10mm\]{geometry}"
    new_margin = r"\\usepackage[top=5mm, bottom=5mm, left=5mm, right=5mm]{geometry}"
    
    # 2. Add \textheight adjustment if geometry package change isn't enough?
    # Actually geometry handles textheight.
    
    # Also I'll make sure vspace halving is applied (it was already, but script can stay same for that part or skip)
    # The previous script already halved vspace. Running it again would quarter it (too small).
    # So I should ONLY change margins here.
    
    count = 0
    margin_pat = re.compile(old_margin)
    
    for filename in os.listdir(target_dir):
        if filename.endswith(".tex"):
            filepath = os.path.join(target_dir, filename)
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            new_content = re.sub(old_margin, new_margin, content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Set 5mm margins in {filename}")
                count += 1
            else:
                print(f"Skipped {filename} (margin pattern match failed)")
                
    print(f"Applied 5mm margins to {count} files in Unit 03.")

if __name__ == "__main__":
    fix_overflow_unit03_extreme()
