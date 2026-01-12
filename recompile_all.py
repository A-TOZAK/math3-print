import os
import subprocess
import time

def recompile_files(start_unit=3, end_unit=3):
    base_dir = "/Users/tozakiakihiro/神教材製作所/04 AI作成問題集/プロトタイプ/3年生_拡張版"
    
    # Unit numbers 01..18
    units = [f"{i:02d}" for i in range(start_unit, end_unit + 1)]
    
    success_count = 0
    fail_count = 0
    
    dir_list = sorted(os.listdir(base_dir))
    
    for item in dir_list:
        if not os.path.isdir(os.path.join(base_dir, item)):
            continue
            
        match = re.match(r'(\d{2})_', item)
        if match and match.group(1) in units:
            unit_dir = os.path.join(base_dir, item, "src")
            pdf_dir = os.path.join(base_dir, item, "PDF")
            
            if not os.path.exists(unit_dir):
                continue
            if not os.path.exists(pdf_dir):
                os.makedirs(pdf_dir)
                
            print(f"Processing Unit: {item}")
            
            # Find all tex files
            tex_files = [f for f in os.listdir(unit_dir) if f.endswith(".tex")]
            
            for tex_file in tex_files:
                tex_path = os.path.join(unit_dir, tex_file)
                
                # Check if PDF already exists and is newer than tex?
                # The user wants to ensure fixes are applied, so we force recompile.
                
                print(f"  Compiling {tex_file}...")
                
                # Run lualatex
                # We run it inside the src directory so relative paths work if any
                cmd = ["lualatex", "-interaction=nonstopmode", tex_file]
                
                try:
                    result = subprocess.run(
                        cmd, 
                        cwd=unit_dir, 
                        capture_output=True, 
                        text=True, 
                        timeout=60 # 60s timeout per file
                    )
                    
                    if result.returncode == 0:
                        # Move PDF to PDF dir
                        pdf_name = tex_file.replace(".tex", ".pdf")
                        src_pdf = os.path.join(unit_dir, pdf_name)
                        dst_pdf = os.path.join(pdf_dir, pdf_name)
                        
                        if os.path.exists(src_pdf):
                            os.rename(src_pdf, dst_pdf)
                            print(f"    Success: {pdf_name}")
                            success_count += 1
                        else:
                             print(f"    Error: PDF not found after compilation for {tex_file}")
                             fail_count += 1
                    else:
                        print(f"    Failed: {tex_file}")
                        # print(result.stderr[:200]) # Print first 200 chars of error
                        fail_count += 1
                        
                except subprocess.TimeoutExpired:
                    print(f"    Timeout: {tex_file}")
                    fail_count += 1
                except Exception as e:
                    print(f"    Error: {e}")
                    fail_count += 1
                    
    print(f"Done. Success: {success_count}, Failed: {fail_count}")

import re
if __name__ == "__main__":
    recompile_files()
