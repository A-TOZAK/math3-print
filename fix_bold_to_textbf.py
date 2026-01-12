import os
import re

def fix_bold_to_textbf():
    target_dir = "/Users/tozakiakihiro/神教材製作所/04 AI作成問題集/プロトタイプ/3年生_拡張版/03_たし算とひき算の筆算/src"
    
    if not os.path.exists(target_dir):
        print("Directory not found")
        return

    # Replace \mathbf with \textbf
    pattern = re.compile(r'\\mathbf')
    replacement = r'\\textbf'
    
    count = 0
    
    for filename in os.listdir(target_dir):
        if filename.endswith(".tex"):
            filepath = os.path.join(target_dir, filename)
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # Simple string replacement is safer for this specific command change
            new_content = content.replace(r'\mathbf', r'\textbf')
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Fixed {filename}")
                count += 1
                
    print(f"Replaced mathbf with textbf in {count} files.")

if __name__ == "__main__":
    fix_bold_to_textbf()
