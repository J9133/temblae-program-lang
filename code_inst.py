import json
from lexor import *

def rcode_inst(self):
    arr = self.make_Token()
    i = 0
    while i < len(arr):
        if arr[i].type == CHAR and arr[i].value == INST_VAR:
            if i + 2 < len(arr) and arr[i + 1].type == CHAR and arr[i + 2].type == EQUAL:
                var_name = arr[i + 1].value
                tokens_inside, j = self.collect_tokens_until_end(arr, i + 3)
                if len(tokens_inside) >= 3 and tokens_inside[0].type == CHAR and tokens_inside[0].value == INST_INPUT and tokens_inside[1].type == TT_LB and tokens_inside[2].type in (STR_I, CHAR):
                    prompt = tokens_inside[2].value
                    self.vars[var_name] = input(prompt)
                    i = j
                    continue
                elif len(tokens_inside) >= 1 and tokens_inside[0].type == CHAR and tokens_inside[0].value == INST_INPUT:
                    self.vars[var_name] = input()
                    i = j
                    continue
                else:
                    try:
                        self.vars[var_name] = self.evaluate_expression(tokens_inside)
                    except Exception as e:
                        print(f"\033[31mERROR: {e}\033[0m")
                    i = j
                    continue
        elif arr[i].type == CHAR and arr[i].value in self.vars:
            if i + 1 < len(arr) and arr[i + 1].type == EQUAL:
                var_name = arr[i].value
                tokens_inside, j = self.collect_tokens_until_end(arr, i + 2)
                if len(tokens_inside) >= 3 and tokens_inside[0].type == CHAR and tokens_inside[0].value == INST_INPUT and tokens_inside[1].type == TT_LB and tokens_inside[2].type in (STR_I, CHAR):
                    prompt = tokens_inside[2].value
                    self.vars[var_name] = input(prompt)
                    i = j
                    continue
                elif len(tokens_inside) >= 1 and tokens_inside[0].type == CHAR and tokens_inside[0].value == INST_INPUT:
                    self.vars[var_name] = input()
                    i = j
                    continue
                else:
                    try:
                        self.vars[var_name] = self.evaluate_expression(tokens_inside)
                    except Exception as e:
                        print(f"\033[31mERROR: {e}\033[0m")
                    i = j
                    continue
        elif arr[i].type == CHAR and arr[i].value == INST_PRINT:
            if i + 1 < len(arr) and arr[i + 1].type == TT_LB:
                j = i + 2
                depth = 1
                tokens_inside = []
                while j < len(arr) and depth > 0:
                    if arr[j].type == TT_LB:
                        depth += 1
                    elif arr[j].type == TT_RB:
                        depth -= 1
                        if depth == 0:
                            break
                    tokens_inside.append(arr[j])
                    j += 1
                if len(tokens_inside) == 3 and tokens_inside[0].type == TT_MINES and tokens_inside[1].type == TT_MINES and tokens_inside[2].type == CHAR and tokens_inside[2].value == CODE_VARS:
                    print(self.vars)
                    i = j + 1
                    continue
                try:
                    result = self.evaluate_expression(tokens_inside)
                    print(result)
                except Exception:
                    print_parts = []
                    for token in tokens_inside:
                        if token.type in (STR_I, CHAR):
                            if token.value in self.vars:
                                print_parts.append(str(self.vars[token.value]))
                            else:
                                print_parts.append(str(token.value))
                        elif token.type in (TT_INT, TT_FLOAT):
                            print_parts.append(str(token.value))
                        else:
                            print_parts.append(str(token.value))
                    print(' '.join(print_parts))
                i = j + 1
                continue
        elif i + 2 < len(arr) and arr[i].type == TT_MINES and arr[i + 1].type == TT_MINES and arr[i + 2].type == CHAR and arr[i + 2].value == CODE_DEL:
            if i + 3 < len(arr) and arr[i + 3].type == CHAR:
                if arr[i + 3].value == CODE_DELALL:
                    self.vars.clear()
                    print("All variables deleted.")
                    i += 4
                    continue
                else:
                    var_to_del = arr[i + 3].value
                    if var_to_del in self.vars:
                        del self.vars[var_to_del]
                        print(f"Variable '{var_to_del}' deleted.")
                    else:
                        print(f"\033[31mERROR: Variable '{var_to_del}' not found\033[0m")
                    i += 4
                    continue
        elif i + 2 < len(arr) and arr[i].type == CHAR and arr[i].value == INST_INPUT and arr[i + 1].type == TT_LB and arr[i + 2].type == TT_RB:
            input()
            i += 3
            continue
        elif i + 3 < len(arr) and arr[i].type == CHAR and arr[i].value == INST_INPUT and arr[i + 1].type == TT_LB and arr[i + 2].type in (STR_I, CHAR) and arr[i + 3].type == TT_RB:
            input(arr[i + 2].value)
            i += 4
            continue
        elif i + 3 < len(arr) and arr[i].type == CHAR and arr[i].value == INST_INT and arr[i + 1].type == TT_LB and arr[i + 2].type == CHAR and arr[i + 3].type == TT_RB:
            try:
                if arr[i + 2].value in self.vars:
                    self.vars[arr[i + 2].value] = int(self.vars[arr[i + 2].value])
                i += 4
                continue
            except Exception as e:
                print(f"\033[31mERROR: {e}\033[0m")
                i += 4
                continue
        elif i + 3 < len(arr) and arr[i].type == CHAR and arr[i].value == INST_STR and arr[i + 1].type == TT_LB and arr[i + 2].type == CHAR and arr[i + 3].type == TT_RB:
            try:
                if arr[i + 2].value in self.vars:
                    self.vars[arr[i + 2].value] = str(self.vars[arr[i + 2].value])
                i += 4
                continue
            except Exception as e:
                print(f"\033[31mERROR: {e}\033[0m")
                i += 4
                continue
        elif arr[i].type == CHAR and arr[i].value == FUNC_INST and arr[i+1].type == CHAR and arr[i+2].type == TT_LB and arr[i+3].type == TT_RB and arr[i+4].type == TT_LSB:
            if arr[i+1].value not in self.funcs:
                Q = False
                ipluse = 4
                func_arr = []
                while Q == False:
                    if arr[i+ipluse].type == TT_RSB:
                        Q = True
                        break
                    else:
                        func_arr.append(arr[i+ipluse])
                    ipluse += 1
                self.funcs[arr[i+1].value] = func_arr
                i += ipluse + 1
                continue
            else:
                print(f"\033[31mERROR: Function '{arr[i+1].value}' already exists\033[0m")
                continue

        
        i += 1
    self.save_vars()
    self.save_func()
    return self.vars
