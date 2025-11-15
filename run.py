from lexor import *

def run():
    with open("app.lang", 'r', encoding='utf-8') as f:
        content = f.read()
    lexer = Lexer(content.lower())
    return lexer.code_inst()

run()

while True:
    r = input(">>> ")
    print(Lexer(r.lower()).code_inst())
