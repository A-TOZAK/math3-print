import os
import re

def fix_bold_in_math():
    target_dir = "/Users/tozakiakihiro/神教材製作所/04 AI作成問題集/プロトタイプ/3年生_拡張版/03_たし算とひき算の筆算/src"
    
    if not os.path.exists(target_dir):
        print("Directory not found")
        return

    # Regex to find \textcolor{answerred}{\bfseries NUMBER}
    # We capture the number in group 1
    pattern = re.compile(r'\\textcolor\{answerred\}\{\\bfseries\s+([0-9]+)\}')
    
    # Replacement: \textcolor{answerred}{\mathbf{NUMBER}}
    replacement = r'\\textcolor{answerred}{\\mathbf{\1}}'
    
    count = 0
    
    for filename in os.listdir(target_dir):
        if filename.endswith(".tex"):
            filepath = os.path.join(target_dir, filename)
            
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
            
            new_content = pattern.sub(replacement, content)
            
            if new_content != content:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                print(f"Fixed {filename}")
                count += 1
                
    print(f"Fixed bold math in {count} files.")

if __name__ == "__main__":
    fix_bold_in_math()
