# test_get_files_info.py
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "functions"))
from get_files_info import get_files_info

print(f"Result for current directory:\n{get_files_info('calculator', '.')}")
print(f"Result for 'pkg' directory:\n{get_files_info('calculator', 'pkg')}")        
print(f"Result for '/bin' directory:\n{get_files_info('calculator', '/bin')}")      
print(f"Result for '../' directory:\n{get_files_info('calculator', '../')}")        
