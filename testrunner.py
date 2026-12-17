from interpreter import Interpreter

fi = input("Which example file? > ")

while True:
    inte = Interpreter(open(f'examples/{fi}.txt',"r").read()).interpret()
    print(inte)
    cmd = input("> ")
    if cmd == "quit":
        break