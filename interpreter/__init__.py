from .lexer import *
# from .parser import *
from .statementparser import *
from .skparser import SKParser
# from .logic import *
# from .logic.sklogic import *
from .logger import *
from .runner import *

class Interpreter(object):
    def __init__(self, text):
        self.text = text

    def interpret(self):
        return self.skinterpret()

    # Lambda code that is currently not in use
    # def interpret(self):
    #     lex = Lexer(self.text)
    #     tok = lex.buildTokens()
    #     log("lexer passed", tok)
        
    #     par = Parser(tok)
    #     n = par.parse()
    #     log("parser passed", n)

    #     lmb = buildLambdaNode(n)
    #     log("build lambda passed", lmb)
        
    #     # temp
    #     return lmb

    def skinterpret(self):
        lex = Lexer(self.text)
        tok = lex.buildTokens()
        # log("lexer passed", tok)
        
        par = Parser(tok)
        n = par.parse()
        # log("statement passed", n)

        run = Runner(n)
        return run.execute()