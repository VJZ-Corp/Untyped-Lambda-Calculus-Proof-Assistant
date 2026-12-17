from .lexer import Token
from . import logger
from . import error
from .skparser import SKParser

class Node(object):
    def __init__(self):
        self.data = None
        self.kids = []
        self.updateData()

    def updateData(self):
        pass

    def __repr__(self):
        return f"""{self.data.__repr__()}: [
{"\n".join(["\n".join(["\t" + i for i in child.__repr__().split("\n")]) for child in self.kids])}      
]"""


# patern to match is <declartion type> <variable> := '<expression>';
# node is declartor
class VariableAssignment(Node):
    def __init__(self, declarator : Token):
        self.declarator = declarator
        self.variable = None 
        self.expression = None
        super().__init__()

    def setVariable(self, val):
        self.variable = val
        self.updateData()

    def setExpression(self, val):
        self.expression = val
        self.updateData()
    
    def updateData(self):
        self.data = self.declarator
        self.kids = [self.variable, self.expression]

# theorem <variable> := '<expression>' { <block> };
class TheoremDeclaration(Node):
    def __init__(self, variable : Token):
        self.variable = variable
        self.LHS = None
        self.RHS = None
        self.block = None
        super().__init__()

    def setLHS(self, val):
        self.LHS = val
        self.updateData()

    def setRHS(self, val):
        self.RHS = val
        self.updateData()

    def setBlock(self, val):
        self.block = val
        self.updateData()

    def updateData(self):
        self.data = self.variable
        self.kids = [self.LHS, self.RHS, self.block]

class BlockStatement(Node):
    def __init__(self):
        super().__init__()
        self.data = "BlockStatement"

# to be implemented
class Command(Node):
    def __init__(self, cmd):
        self.cmd = cmd
        super().__init__()

    def addParam(self, param):
        self.kids.append(param)

    def updateData(self):
        self.data = self.cmd
        self.kids = []

class Parser(object):
    EXPECTED = {
        Token.LAMBDA : [Token.VARIABLE]
    }
    LEFT = [Token.LPAREN, Token.LBRACE, Token.QUOTE]
    RIGHT = [Token.RPAREN, Token.RBRACE, Token.QUOTE]
    PAIRS = {
        Token.RPAREN : Token.LPAREN,
        Token.RBRACE : Token.LBRACE,
        Token.LPAREN : Token.RPAREN,
        Token.LBRACE : Token.RBRACE,
        Token.QUOTE : Token.QUOTE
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
            if self.tokList[i].tokenType in Parser.LEFT and (len(stack) == 0 or not (self.tokList[i].tokenType == stack[-1].tokenType == Token.QUOTE)):
                stack.append(self.tokList[i])
                pstack.append(i)
            elif self.tokList[i].tokenType in Parser.RIGHT:
                if len(stack) == 0 or Parser.PAIRS[self.tokList[i].tokenType] != stack[-1].tokenType:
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

    def ensureMatch(self, matchers, fatal=True):
        for i in range(len(matchers)):
            if self.tokList[self.pointer + i].tokenType != matchers[i]:
                if fatal:
                    error.error(
                        errData = {
                            "type" : "SYNTAX ERROR",
                            "message" : f"UNEXPECTED \'{self.tokList[self.pointer + i].tokenValue}\' FOUND."
                        }
                    )
                return False
        return True

    def buildAST(self, stop=-1):
        if stop == -1:
            stop = len(self.tokList)
        root = BlockStatement()
        # logger.log("ast started")
        while self.pointer < stop:
            curr = self.tokList[self.pointer]
            toAdd = None
            if curr.tokenType in [Token.DEFINE]:
                toAdd = VariableAssignment(curr)
                self.pointer += 1
                # logger.log(self.tokList[self.pointer])
                if self.ensureMatch([Token.VARIABLE, Token.SETEQ, Token.QUOTE]):
                    toAdd.setVariable(self.tokList[self.pointer])
                    toAdd.setExpression(self.buildExprAST(self.pointer+3, self.matchDict[self.pointer+2]))
                    self.pointer = self.matchDict[self.pointer+2] + 1
            elif curr.tokenType in [Token.THEOREM]:
                self.pointer += 1
                # logger.log(self.tokList[self.pointer])
                if self.ensureMatch([Token.VARIABLE, Token.SETEQ, Token.QUOTE]):
                    # logger.log("pass")
                    toAdd = TheoremDeclaration(self.tokList[self.pointer])
                    toAdd.setLHS(self.buildExprAST(self.pointer+3, self.matchDict[self.pointer+2]))
                    self.pointer = self.matchDict[self.pointer+2] + 1
                    if self.ensureMatch([Token.EQUAL, Token.QUOTE]):
                        toAdd.setRHS(self.buildExprAST(self.pointer+2, self.matchDict[self.pointer+1]))
                        self.pointer = self.matchDict[self.pointer+1] + 1
                    if self.ensureMatch([Token.LBRACE]):
                        old = self.pointer
                        self.pointer += 1
                        toAdd.setBlock(self.buildAST(self.matchDict[old]))
                        self.pointer = self.matchDict[old] + 1
            elif curr.tokenType in [Token.REDUCE, Token.UNRAVEL, Token.REFL, Token.SYMM]:
                toAdd = Command(curr)
                if curr.tokenType == Token.REDUCE:
                    self.pointer += 1
                    if self.ensureMatch([Token.QUOTE]):
                        toAdd.addParam(self.buildExprAST(self.pointer+1, self.matchDict[self.pointer]))
                        self.pointer = self.matchDict[self.pointer] + 1
                elif curr.tokenType == Token.UNRAVEL:
                    self.pointer += 1
                    if self.ensureMatch([Token.VARIABLE]):
                        toAdd.addParam(self.tokList[self.pointer])
                        self.pointer += 1
                elif curr.tokenType == Token.REFL:
                    self.pointer += 1
                elif curr.tokenType == Token.SYMM:
                    self.pointer += 1
            else:
                error.error(
                    errData = {
                        "type" : "SYNTAX ERROR",
                        "message" : f"UNEXPECTED TOKEN: {self.tokList[self.pointer]}"
                    }
                )
            if self.ensureMatch([Token.SEMICOLON]):
                root.kids.append(toAdd)
                self.pointer += 1
        return root

    def buildExprAST(self, start, stop):
        consideration = self.tokList[start:stop]
        expparse = SKParser(consideration)
        return expparse.parse()