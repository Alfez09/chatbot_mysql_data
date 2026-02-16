import sys
import os
import traceback

project_root = os.path.dirname(os.path.abspath('rag/sql_agent.py'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

print('Attempting to compile and check syntax...')
with open('rag/sql_agent.py', 'r') as f:
    code = f.read()
    
try:
    compile(code, 'rag/sql_agent.py', 'exec')
    print('✅ Syntax is valid')
except SyntaxError as e:
    print(f'❌ Syntax error: {e}')
    print(f'  Line {e.lineno}: {e.text}')
    sys.exit(1)

print('\nAttempting to execute module...')
try:
    exec(code)
    print('✅ Module executed')
except Exception as e:
    print(f'❌ Execution error: {e}')
    traceback.print_exc()
