import os
import subprocess
import re

def check_pages(start_unit=3, end_unit=3):
    base_dir = "/Users/tozakiakihiro/神教材製作所/04 AI作成問題集/プロトタイプ/3年生_拡張版"
    units = [f"{i:02d}" for i in range(start_unit, end_unit + 1)]
    
    overflow_files = []
    
    for item in sorted(os.listdir(base_dir)):
        if not os.path.isdir(os.path.join(base_dir, item)):
            continue
            
        match = re.match(r'(\d{2})_', item)
        if match and match.group(1) in units:
            pdf_dir = os.path.join(base_dir, item, "PDF")
            if not os.path.exists(pdf_dir):
                continue
                
            for filename in os.listdir(pdf_dir):
                if filename.endswith(".pdf"):
                    filepath = os.path.join(pdf_dir, filename)
                    
                    # Use mdls to check page count on macOS
                    try:
                        result = subprocess.run(
                            ["mdls", "-name", "kMDItemNumberOfPages", "-raw", filepath],
                            capture_output=True, text=True
                        )
                        if result.returncode == 0:
                            try:
                                pages = int(result.stdout.strip())
                                if pages > 1:
                                    print(f"Overflow ({pages} pages): {item}/PDF/{filename}")
                                    overflow_files.append(filepath)
                            except ValueError:
                                pass # Could not parse
                    except Exception as e:
                        print(f"Error checking {filename}: {e}")

    print(f"Total overflow files: {len(overflow_files)}")

if __name__ == "__main__":
    check_pages()
