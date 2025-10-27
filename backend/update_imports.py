#!/usr/bin/env python3
"""
批量替换所有Python文件中的导入路径
将 from open_agent 替换为 from easyagent
"""
import os
import re

def replace_import_paths(root_dir):
    """遍历目录并替换导入路径"""
    pattern = re.compile(r'from open_agent(\s+import|\.)')
    count = 0
    
    for dirpath, dirnames, filenames in os.walk(root_dir):
        # 排除 __pycache__ 目录
        if '__pycache__' in dirpath:
            continue
            
        for filename in filenames:
            if filename.endswith('.py'):
                file_path = os.path.join(dirpath, filename)
                try:
                    with open(file_path, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                except UnicodeDecodeError:
                    # 尝试其他编码
                    try:
                        with open(file_path, 'r', encoding='gbk') as f:
                            content = f.read()
                    except Exception as e:
                        print(f"无法读取文件 {file_path}: {e}")
                        continue
                
                # 替换导入路径
                new_content = pattern.sub(r'from easyagent\1', content)
                
                # 如果内容有变化，写回文件
                if new_content != content:
                    try:
                        with open(file_path, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                        count += 1
                        print(f"已更新: {file_path}")
                    except Exception as e:
                        print(f"无法写入文件 {file_path}: {e}")
    
    return count

if __name__ == '__main__':
    backend_dir = os.path.dirname(os.path.abspath(__file__))
    print(f"开始替换 {backend_dir} 中的导入路径...")
    updated_count = replace_import_paths(backend_dir)
    print(f"替换完成！总共更新了 {updated_count} 个文件")