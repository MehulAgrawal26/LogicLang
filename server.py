from flask import Flask, request, jsonify
from flask_cors import CORS
import sys
from io import StringIO
from simple_lang_interpreter import SimpleLangInterpreter

app = Flask(__name__)
CORS(app)  # Allows your HTML to talk to this Python script

@app.route('/run', methods=['POST'])
def run_code():
    data = request.json
    code = data.get('code', '')
    
    # 1. Setup the Interpreter
    bot = SimpleLangInterpreter()
    
    # 2. Capture the 'print' output
    # We redirect the system's standard output to a variable instead of the console
    old_stdout = sys.stdout
    sys.stdout = mystdout = StringIO()
    
    try:
        # 3. Run the code
        bot.execute_block(code)
    except Exception as e:
        print(f"Error: {e}")
        
    # 4. Reset stdout and get the result
    sys.stdout = old_stdout
    output = mystdout.getvalue()
    
    return jsonify({
        'output': output,
        'memory': bot.variables  # Send variable state to frontend
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)