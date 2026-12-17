from . import logger
from . import error

class Token(object):
    LAMBDA = "LAMBDA"
    THEOREM = "THEOREM"
    PROOF = "PROOF"
    EVAL = "EVAL"
    DOT = "DOT"
    LPAREN = "LPAREN"
    RPAREN = "RPAREN"
    LBRACE = "LBRACE"
    RBRACE = "RBRACE"
    SEMICOLON = "SEMICOLON"
    EQUAL = "EQUAL"
    VARIABLE = "VARIABLE"
    REDUCE = "REDUCE"
    QUOTE = "QUOTE"
    COLON = "COLON"
    SETEQ = "SETEQ"
    COMMENT = "COMMENT"
    DEFINE = "DEFINE"
    UNRAVEL = "UNRAVEL"
    PIPE = "PIPE"
    REFL = "REFL"
    SYMM = "SYMM"
    S = "S"
    K = "K"
    
    QUICKMAP = {
        "lambda" : LAMBDA,
        "theorem" : THEOREM,
        "proof" : PROOF,
        "eval" : EVAL,
        "reduce" : REDUCE,
        "define" : DEFINE,
        "unravel" : UNRAVEL,
        "refl" : REFL,
        "symm" : SYMM,
        "S" : S,
        "K" : K,
        "\'" : QUOTE,
        "." : DOT,
        "(" : LPAREN,
        ")" : RPAREN,
        "{" : LBRACE,
        "}" : RBRACE,
        ";" : SEMICOLON,
        "=" : EQUAL,
        ":" : COLON,
        "|" : PIPE,
        "#" : COMMENT
    }

    DOUBLEMAP = {
        ":=" : SETEQ,
    }
    
    def __init__(self, tokenType, tokenValue):
        self.tokenType = tokenType
        self.tokenValue = tokenValue

    def isNone(self):
        return self.tokenType == self.tokenValue == None

    def __repr__(self):
        return f"({self.tokenType}, \'{self.tokenValue}\')"

    def __eq__(self, other):
        if not isinstance(other, Token):
            return False
        return self.tokenType == other.tokenType and self.tokenValue == other.tokenValue

class Lexer(object):
    WHITESPACE = " \n\t"
    ALPHA = "QWERTYUIOPASDFGHJKLZXCVBNMqwertyuiopasdfghjklzxcvbnm"
    NUMERIC = "1234567890"
    OPERATIONS = "+-*/"
    VARALLOWED = ALPHA + NUMERIC + OPERATIONS
    # INVALID = "!@#$%^&*?<>~`\\\""
    INVALID = "`\""
    
    def __init__(self, text):
        self.text = text + "\n"
        self.position = 0
        self.curr = ""
        self.bad = [None, Token(Token.VARIABLE, '')]

    def buildTokens(self):
        ret = []
        self.position = 0
        while self.position < len(self.text):
            ret.append(self.nextToken())
            if ret[-1] in self.bad:
                ret.pop(-1)
        return ret

    def advance(self, ext=1):
        self.position += ext
        while self.position < len(self.text) and self.text[self.position] in Lexer.WHITESPACE:
            self.position += 1
    
    def nextToken(self):
        if self.text[self.position] in Token.QUICKMAP:
            old = self.position # move out?
            if Token.QUICKMAP[self.text[old]] == Token.COMMENT:
                while self.position < len(self.text) and self.text[self.position] != "\n":
                    self.position += 1
                self.position += 1
                return None
            if old + 1 >= len(self.text):
                self.advance()
                return Token(Token.QUICKMAP[self.text[old]], self.text[old])
            elif self.text[old:old+2] in Token.DOUBLEMAP:
                self.advance(2)
                return Token(Token.DOUBLEMAP[self.text[old:old+2]], self.text[old:old+2])
            self.advance()
            return Token(Token.QUICKMAP[self.text[old]], self.text[old])
        old = self.position
        if self.text[self.position] in Lexer.INVALID:
            error.error(
                errData = {
                    "type" : "SYNTAX ERROR",
                    "message" : f"INVALID CHARACTER \'{self.text[self.position]}\' FOUND."
                }
            )
        while self.position < len(self.text) and self.text[self.position] in Lexer.VARALLOWED:
            self.position += 1
            if self.text[self.position] in Lexer.INVALID:
                error.error(
                    errData = {
                        "type" : "SYNTAX ERROR",
                        "message" : f"INVALID CHARACTER {self.text[self.position]} FOUND."
                    }
                )
        self.curr = self.text[old:self.position]
        if self.curr.lower() in Token.QUICKMAP:
            self.advance(ext=0)
            return Token(Token.QUICKMAP[self.curr], self.curr)
        self.advance(ext=0)
        return Token(Token.VARIABLE, self.curr)

    def reassemble(self, tokenList, jn=" "):
        return jn.join([tok.tokenValue for tok in tokenList])
