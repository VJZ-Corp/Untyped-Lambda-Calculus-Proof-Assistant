from .lexer import Token
from . import logger
from . import error

class SKNode(object):
    def __init__(self, data, kids=[]):
        self.data = data
        self.kids = kids
        self.nominated = False

    def __repr__(self):
        return f"""{self.data.__repr__()}: [
{"\n".join(["\n".join(["\t" + i for i in child.__repr__().split("\n")]) for child in self.kids])}      
]"""

class SKParser(object):
    EXPECTED = {
        Token.LAMBDA : [Token.VARIABLE]
    }
    LEFT = [Token.LPAREN, Token.LBRACE]
    RIGHT = [Token.RPAREN, Token.RBRACE]
    PAIRS = {
        Token.RPAREN : Token.LPAREN,
        Token.RBRACE : Token.LBRACE,
        Token.LPAREN : Token.RPAREN,
        Token.LBRACE : Token.RBRACE,
    }
   
    def __init__(self, toks):
        self.tokList = toks
        self.pointer = 0
        self.matchDict = dict()

    def parse(self):
        self.parenthesisMatch()
        return self.buildAST()
   
    def parenthesisMatch(self):
        stack = []
        pstack = []
        for i in range(len(self.tokList)):
            if self.tokList[i].tokenType in SKParser.LEFT:
                stack.append(self.tokList[i])
                pstack.append(i)
            if self.tokList[i].tokenType in SKParser.RIGHT:
                if len(stack) == 0 or SKParser.PAIRS[self.tokList[i].tokenType] != stack[-1].tokenType:
                    error.error(
                        errData = {
                            "type" : "SYNTAX ERROR",
                            "message" : f"UNEXPECTED \'{self.tokList[i].tokenValue}\' FOUND."
                        }
                    )
               
                stack.pop()
                self.matchDict[pstack.pop()] = i
        if len(stack) > 0:
            error.error(
                errData = {
                    "type" : "SYNTAX ERROR",
                    "message" : f"UNCLOSED \'{stack[-1].tokenValue}\'."
                }
            )

    def buildAST(self, stop=-1):
        if stop == -1:
            stop = len(self.tokList)
        if self.pointer >= stop:
            return None
        nom = False
        if self.tokList[self.pointer].tokenType == Token.PIPE:
            self.pointer += 1
            logger.log("yessir", self.tokList[self.pointer])
            nom = True
        while self.tokList[self.pointer].tokenType in SKParser.LEFT:
            self.pointer += 1
            if self.pointer >= stop:
                return None
        if self.tokList[self.pointer].tokenType == Token.PIPE:
            self.pointer += 1
            logger.log("yessir 2", self.tokList[self.pointer])
            nom = True
        root = SKNode(self.tokList[self.pointer], kids=[])
        root.nominated = nom
        self.pointer += 1
        while self.pointer < stop:
            if self.tokList[self.pointer].tokenType in SKParser.RIGHT:
                self.pointer += 1
                continue
            nom = False
            if self.tokList[self.pointer].tokenType == Token.PIPE:
                self.pointer += 1
                nom = True
            if self.tokList[self.pointer].tokenType in SKParser.LEFT:
                end = self.matchDict[self.pointer]
                self.pointer += 1
                root.kids.append(self.buildAST(end))
                self.pointer = end
                root.kids[-1].nominated = root.kids[-1].nominated or nom
            else:
                root.kids.append(SKNode(self.tokList[self.pointer], kids=[]))
                root.kids[-1].nominated = root.kids[-1].nominated or nom
            self.pointer += 1
        if len(root.kids) == 2:
            logger.log("hehe", root.kids, root.nominated)
        return root
