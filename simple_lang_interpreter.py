import re
import sys

class SimpleLangInterpreter:
    def __init__(self):
        self.variables = {}
        self.functions = {}  # Stores function code: { "name": ["line1", "line2"] }
        self.output_log = []
        self.in_function_def = False
        self.current_function_name = ""
        self.current_function_lines = []

    def _get_value(self, token):
        """Helper to resolve numbers or variables."""
        token = token.strip()
        if token.isdigit():
            return int(token)
        # Handle negative numbers
        if token.startswith('-') and token[1:].isdigit():
            return int(token)
        # Handle strings (quoted)
        if token.startswith('"') and token.endswith('"'):
            return token.strip('"')
        
        # Variable lookup
        if token in self.variables:
            return self.variables[token]
        else:
            raise ValueError(f"Unknown variable or value: '{token}'")

    def sanitize_voice_input(self, text):
        """Standardizes voice input and fixes run-on sentences."""
        text = text.lower().strip()
        
        # 1. Fix Speech Glitches
        replacements = {
            "where able": "variable", "vary able": "variable",
            "equals": "=", "set 2": "set to",
            "display": "show me", "print": "show me",
            "ask user for": "ask user for"
        }
        for old, new in replacements.items():
            text = text.replace(old, new)

        # 2. Fix 'Show' -> 'Show Me' (but not 'show me me')
        text = re.sub(r'\bshow\b(?! me)', 'show me', text)

        # 3. Auto-Enter (Split run-on sentences)
        # Keywords that start a new command
        keywords = [
            "create variable", "show me", "add", "subtract", "multiply", "divide",
            "repeat", "check if", "end loop", "stop", 
            "define function", "end function", "call", "while", "otherwise", "end check"
        ]
        
        for kw in keywords:
            # Look for keyword preceded by whitespace, replace with \n + keyword
            pattern = r'\s+(' + re.escape(kw) + r')'
            text = re.sub(pattern, r'\n\1', text)
            
        return text

    def parse_line(self, line):
        """Parses and executes a single line of code."""
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("//"):
            return

        # --- 1. VARIABLE CREATION ---
        # Match: create variable [name] = [value]
        match = re.match(r'create variable (.*?) = (.*)', line)
        if match:
            name = match.group(1).strip()
            val_str = match.group(2).strip()
            try:
                self.variables[name] = self._get_value(val_str)
                print(f"[Mem] {name} = {self.variables[name]}")
            except Exception as e:
                print(f"Error creating variable: {e}")
            return

        # --- 2. SHOW ME ---
        # Match: show me [var_name] OR "string"
        match = re.match(r'show me (.*)', line)
        if match:
            content = match.group(1).strip()
            try:
                val = self._get_value(content)
                print(f">> {val}")
                self.output_log.append(str(val))
            except Exception as e:
                print(f"Error showing value: {e}")
            return

        # --- 3. MATH OPERATIONS ---
        # Match: add/subtract/multiply/divide [val] to/from/by [var]
        # Regex explanation: (operation) (value) (preposition) (variable)
        match = re.match(r'(add|subtract|multiply|divide) (.*?) (?:to|from|by) (.*)', line)
        if match:
            op = match.group(1)
            val_token = match.group(2)
            target_var = match.group(3).strip()

            try:
                val = self._get_value(val_token)
                if target_var not in self.variables:
                    print(f"Error: Variable '{target_var}' not found.")
                    return

                if op == "add":
                    self.variables[target_var] += val
                elif op == "subtract":
                    self.variables[target_var] -= val
                elif op == "multiply":
                    self.variables[target_var] *= val
                elif op == "divide":
                    self.variables[target_var] //= val # Integer division

                print(f"[Math] {target_var} is now {self.variables[target_var]}")
            except Exception as e:
                print(f"Math Error: {e}")
            return

        # --- 4. CALL FUNCTION ---
        match = re.match(r'call (.*)', line)
        if match:
            func_name = match.group(1).strip()
            if func_name in self.functions:
                print(f"[Func] Calling {func_name}...")
                self.execute_block("\n".join(self.functions[func_name]))
            else:
                print(f"Error: Function '{func_name}' undefined.")
            return
            
        # --- 5. STOP ---
        if line == "stop":
            raise StopIteration("Stop command")

    def _find_matching_end(self, lines, start_index, end_keyword):
        """Helper to find the closing 'end loop', 'end check', etc."""
        nesting = 1
        i = start_index
        while i < len(lines) and nesting > 0:
            current = lines[i].strip()
            # Logic to track nesting could be added here for nested loops
            # For simplicity in this hackathon version, we assume flat structure or careful usage
            if current == end_keyword:
                return i
            i += 1
        return i

    def execute_block(self, code_text):
        """Main execution engine that handles Control Flow (Loops, Ifs, Funcs)."""
        lines = code_text.split('\n')
        i = 0
        
        while i < len(lines):
            line = lines[i].strip()
            
            if not line or line.startswith("#") or line.startswith("//"):
                i += 1
                continue

            # --- A. FUNCTION DEFINITION ---
            if line.startswith("define function"):
                # Extract name
                parts = line.split()
                if len(parts) >= 3:
                    func_name = " ".join(parts[2:]) # Handle "my function"
                    
                    # Find end
                    end_idx = self._find_matching_end(lines, i + 1, "end function")
                    
                    # Store lines inside
                    func_body = lines[i+1 : end_idx]
                    self.functions[func_name] = func_body
                    print(f"[Def] Function '{func_name}' defined.")
                    
                    i = end_idx + 1
                    continue

            # --- B. CHECK IF (IF/ELSE) ---
            elif line.startswith("check if"):
                # Syntax: check if x > 10
                # We need to find "otherwise" (else) and "end check"
                try:
                    # Parse Condition
                    match = re.match(r'check if (.*?) is (greater|less|equal) (?:than|to)? (.*)', line)
                    if match:
                        var_a = self._get_value(match.group(1))
                        op = match.group(2)
                        var_b = self._get_value(match.group(3))
                        
                        condition = False
                        if op == "greater": condition = var_a > var_b
                        elif op == "less": condition = var_a < var_b
                        elif op == "equal": condition = var_a == var_b
                        
                        # Find Blocks
                        end_check_idx = self._find_matching_end(lines, i+1, "end check")
                        
                        # Look for 'otherwise'
                        else_idx = -1
                        for k in range(i+1, end_check_idx):
                            if lines[k].strip() == "otherwise":
                                else_idx = k
                                break
                        
                        # Execute based on condition
                        if condition:
                            # Run 'If' block (from here to else OR end)
                            limit = else_idx if else_idx != -1 else end_check_idx
                            block = "\n".join(lines[i+1 : limit])
                            self.execute_block(block)
                        else:
                            # Run 'Else' block if it exists
                            if else_idx != -1:
                                block = "\n".join(lines[else_idx+1 : end_check_idx])
                                self.execute_block(block)
                        
                        i = end_check_idx + 1
                        continue
                except Exception as e:
                    print(f"Logic Error: {e}")

            # --- C. WHILE LOOP ---
            elif line.startswith("while"):
                # Syntax: while x is less than 10
                match = re.match(r'while (.*?) is (greater|less) than (.*)', line)
                if match:
                    var_name = match.group(1).strip() # Name of var to check
                    op = match.group(2)
                    target_val_expr = match.group(3).strip()
                    
                    end_loop_idx = self._find_matching_end(lines, i+1, "end loop")
                    block_lines = lines[i+1 : end_loop_idx]
                    block_code = "\n".join(block_lines)
                    
                    # Loop Execution
                    # Safety Break to prevent infinite loops in demo
                    max_loops = 100 
                    count = 0
                    
                    try:
                        while count < max_loops:
                            # Re-evaluate condition every time
                            curr_val = self._get_value(var_name)
                            target_val = self._get_value(target_val_expr)
                            
                            if op == "less" and not (curr_val < target_val): break
                            if op == "greater" and not (curr_val > target_val): break
                            
                            # Run block
                            self.execute_block(block_code)
                            count += 1
                    except StopIteration:
                        pass # Handle 'stop' command
                        
                    i = end_loop_idx + 1
                    continue

            # --- D. REPEAT LOOP (Old simplified loop) ---
            elif line.startswith("repeat"):
                 # Simple parsing for backward compatibility
                 parts = line.split()
                 count = int(parts[1])
                 end_index = self._find_matching_end(lines, i + 1, "end loop")
                 block = "\n".join(lines[i+1:end_index])
                 for _ in range(count):
                     self.execute_block(block)
                 i = end_index + 1
                 continue

            # --- EXECUTE SINGLE COMMAND ---
            try:
                self.parse_line(line)
            except StopIteration:
                return # Exit this block entirely
            i += 1