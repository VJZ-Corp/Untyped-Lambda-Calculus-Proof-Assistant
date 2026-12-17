# THIS CODE IS NOT UP TO DATE

from .lexer import Token
from . import logger
from . import error

class Node(object):
    def __init__(self, data, kids=[]):
        self.data = data
        self.kids = kids

    def __repr__(self):
        return f"""{self.data.__repr__()}: [
{"\n".join(["\n".join(["\t" + i for i in child.__repr__().split("\n")]) for child in self.kids])}      
]"""

class Parser(object):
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
        self.pointer = -1
        self.matchDict = dict()

    def parse(self):
        self.parenthesisMatch()
        return self.buildAST()
   
    def parenthesisMatch(self):
        stack = []
        pstack = []
        for i in range(len(self.tokList)):
            if self.tokList[i].tokenType in Parser.LEFT:
                stack.append(self.tokList[i])
                pstack.append(i)
            if self.tokList[i].tokenType in Parser.RIGHT:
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

    # simple DFA
    def stateChange(self, st, seen):
        state = st[0]
        if state == "start" and seen == Token.LAMBDA:
            return ("LNV", [Token.VARIABLE]) # Lambda No Variable
        if state == "start" and seen == Token.VARIABLE:
            return ("eval", [Token.VARIABLE, Token.LPAREN])
        if state == "start" and seen == Token.LPAREN:
            return ("eval", [Token.VARIABLE, Token.LPAREN])
        if state == "LNV" and seen == Token.VARIABLE:
            return ("LV", [Token.VARIABLE, Token.DOT]) # Lambda Variable, allows Currying
        if state == "LV" and seen == Token.DOT:
            return ("LEXP", [Token.VARIABLE, Token.LPAREN])
        if state == "eval" and seen == Token.VARIABLE:
            return ("eval", [Token.VARIABLE, Token.LPAREN])
        return st

    # for lambdas only for now
    def buildAST(self, stop=-1):
        if stop == -1:
            stop = len(self.tokList)
        state = ("start", [Token.LAMBDA, Token.VARIABLE, Token.LPAREN])
        node = None
        root = None
        curr = None
        node = Node(Token(None, None), kids=[])
        root = node
        newNode = None
        """
        pseudo-code:

        init root, node
        while pointer not at stop:
            update state via DFA
            get next token based on state
            if token is left paren/brack or state dictates subexp:
                buildAST(stop=rparen/brack or something)
                nextToken // should be a parenthesis so just discard... unless the second case of the or statement?
            use state to determine left vs. right

        instead of an eval node, i think ill just to
        lambda left -> variable
        lambda right -> expression
        lambda far right -> inputs
        """
        while self.pointer + 1 < stop:
            curr = self.nextToken(expected=state[1])
            if curr[0] in Parser.LEFT:
                end = self.matchDict[self.pointer]
                newNode = self.buildAST(stop=end)
                self.nextToken(expected=[Token.RPAREN]) # move past this
            else:
                if state[0] == "LV" and curr[0] == Token.DOT:
                    newNode = self.buildAST(stop=stop)
                else:
                    newNode = Node(curr[2])
            state = self.stateChange(state, curr[0])
            if node.data.isNone():
                if newNode.kids != []:
                    node = Node(Token(Token.EVAL, "eval"), [newNode])
                    root = node
                else:
                    node.data = newNode.data
                newNode = None
            else:
                node.kids.append(newNode)
                newNode = None
        return root

    def nextToken(self, expected=[]):
        self.pointer += 1
        if self.pointer > len(self.tokList):
            return (False, False, False)
        if self.tokList[self.pointer].tokenType in expected or expected == []:
            return (self.tokList[self.pointer].tokenType, self.tokList[self.pointer].tokenValue, self.tokList[self.pointer])
        # ERROR
        error.error(
            errData = {
                "type" : "SYNTAX ERROR",
                "message" : f"UNEXPECTED \'{self.tokList[self.pointer].tokenValue}\' FOUND. EXPECTED {" ".join(expected)} TOKENS INSTEAD."
            }
        )
        return (False, False, False) 

# parenthesis match first, then recur?
