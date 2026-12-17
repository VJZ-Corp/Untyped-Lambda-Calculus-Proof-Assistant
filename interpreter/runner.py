from .lexer import Token
from . import logger
from . import error
from .statementparser import Parser, Node
from .logic.models import *

class Runner(object):
    def __init__(self, AST : Node):
        self.AST = AST
        self.truth = [] # list of true Assertions
        self.model = Model("e")

    def execute(self):
        return self.run(self.AST)

    def run(self, AST, inheritedContext = dict()):
        # context contains variable bindings and stuff
        context = inheritedContext.copy() # local context, dict
        pointer = 0
        latest = None

        while pointer < len(AST.kids):
            curr = AST.kids[pointer]
            cmd = curr.data
            if cmd == "BlockStatement":
                self.run(curr, context)
            # no longer a string
            elif cmd.tokenType == Token.DEFINE: 
                x = curr.kids[0].tokenValue
                v = curr.kids[1]
                if x in context:
                    error.error(
                        errData = {
                            "type" : "ASSIGNMENT ERROR",
                            "message" : f"TRIED TO ASSIGN TO VARIABLE \'{x}\' BUT VARIABLE WAS ALREADY ASSIGNED."
                        }
                    )
                else:
                    context[x] = v
            elif cmd.tokenType == Token.VARIABLE: # theorem!
                latest = self.workTheorem(curr.block, curr.LHS, curr.RHS, context)
                context[cmd.tokenValue] = 0
            pointer += 1
        return latest

    def workTheorem(self, AST, LHS, RHS, inheritedContext = dict()):
        context = inheritedContext.copy() # local context, dict
        pointer = 0
        logger.log(context)

        # temp solution
        temp = TruthEnv(SKAssertion(LHS, RHS, context), context, self.model)
        
        while pointer < len(AST.kids):
            curr = AST.kids[pointer]
            cmd = curr.data
            # rework later
            # if cmd == "BlockStatement":
            #     self.run(curr, context)
            # no longer a string
            if cmd.tokenType == Token.REDUCE: 
                x = curr.kids[0]
                temp.reduce(x)
                # print(temp)
            elif cmd.tokenType == Token.REFL:
                temp.refl()
                if temp.qed:
                    return temp
            elif cmd.tokenType == Token.SYMM:
                temp.symm()
            elif cmd.tokenType == Token.VARIABLE: # theorem!
                self.workTheorem(curr.block, curr.LHS, curr.RHS, context)
                context[cmd.tokenValue] = 0
            pointer += 1
        return temp