# ⚡ LogicLang IDE

A natural language programming language with voice support and a professional web-based IDE.

![LogicLang IDE](https://img.shields.io/badge/Language-Python-blue)
![Version](https://img.shields.io/badge/Version-1.0-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 🌟 Features

### Interpreter Core
- 🗣️ **Natural Language Syntax** - Write code using plain English commands
- 🎤 **Voice Input Support** - Code using your voice (Web Speech API)
- 📝 **Multi-Word Variables** - Variable names can contain spaces (`high score`, `player one`)
- 🔧 **Advanced Math** - Add, subtract, multiply, divide with variable support
- 🔄 **Control Flow** - If/else, while loops, repeat loops, functions
- 💾 **Function Definitions** - Define and call reusable functions
- 🛑 **Error Handling** - Robust error messages and safety limits

### Professional IDE
- 🎨 **Hacker Theme** - Dark mode with neon green aesthetics
- 🔍 **RAM Viewer** - Live variable debugger showing memory state
- 📚 **Example Loader** - Quick-load working code examples
- 💾 **Download Code** - Save your programs as `.ll` files
- 🎤 **Voice Coding** - Speak your code instead of typing
- 💿 **Auto-Save** - Never lose your work with localStorage

## 🚀 Quick Start

### Prerequisites
```bash
pip install flask flask-cors
```

### Running the Application

1. **Start the Backend:**
```bash
python server.py
```

2. **Open the IDE:**
   - Open `index.html` in Chrome browser
   - Or visit `http://127.0.0.1:5000`

3. **Write Code:**
   - Type commands or use voice input
   - Click "▶ RUN" to execute
   - View output in terminal and variables in RAM viewer

## 📖 Language Syntax

### Variables
```logiclang
create variable score = 100
create variable high score = 250
```

### Math Operations
```logiclang
add 50 to score
subtract 10 from score
multiply score by 2
divide score by 2
```

### Output
```logiclang
show me score
show me "Hello World"
```

### Conditionals
```logiclang
check if score is greater than 100
  show me "You win!"
otherwise
  show me "Try again"
end check
```

### Loops
```logiclang
repeat 5 times
  add 1 to score
end loop

while score is less than 100
  add 10 to score
end loop
```

### Functions
```logiclang
define function greet
  show me "Hello from function!"
end function

call greet
```

## 🎯 Example Programs

### Simple Math
```logiclang
create variable score = 100
add 50 to score
multiply score by 2
show me score
show me "Math complete!"
```

### While Loop
```logiclang
create variable count = 0
while count is less than 5
  add 1 to count
  show me count
end loop
```

### Function Demo
```logiclang
define function greet
  show me "Hello from a function!"
  create variable msg = 42
  show me msg
end function

call greet
```

## 📁 Project Structure

```
Project_MergeConflict/
├── simple_lang_interpreter.py  # Core interpreter engine
├── server.py                    # Flask backend API
├── index.html                   # Web IDE frontend
├── demo.txt                     # Example programs
└── README.md                    # This file
```

## 🛠️ Technical Details

### Backend
- **Language:** Python 3
- **Framework:** Flask with CORS
- **Parsing:** Regex-based pattern matching
- **Safety:** Recursion limits, loop iteration caps

### Frontend
- **HTML5** - Semantic structure
- **CSS3** - Hacker theme styling
- **Vanilla JavaScript** - No dependencies
- **Web Speech API** - Voice recognition

### Features Implementation
- ✅ Multi-word variable names via regex groups
- ✅ Voice input sanitization (auto-split run-on sentences)
- ✅ Function pre-processing and storage
- ✅ If/else with `otherwise` keyword
- ✅ While loops with safety limits
- ✅ Live memory debugging

## 🎤 Voice Coding

LogicLang supports voice input with automatic corrections:

**Say:** "create variable score equals 10 show me score"  
**Interprets as:**
```logiclang
create variable score = 10
show me score
```

The sanitization engine automatically:
- Fixes typos ("where able" → "variable")
- Splits run-on sentences into separate commands
- Normalizes synonyms ("print" → "show me")

## 🔧 Development

### Running Tests
```bash
python simple_lang_interpreter.py demo.txt
```

### File Execution
```bash
python simple_lang_interpreter.py your_program.ll
```

## 📝 License

MIT License - Feel free to use this project for learning and experimentation!

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Report bugs
- Suggest features
- Submit pull requests

## 👨‍💻 Author

Created as a natural language programming experiment with voice support.

## 🙏 Acknowledgments

- Flask framework for the backend
- Web Speech API for voice recognition
- The hackathon community for inspiration

---

**Made with ⚡ by a passionate developer**
