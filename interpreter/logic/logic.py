from .lexer import Token
from .parser import Node
from . import logger
from . import error

# this class should be purely internal, never actually used (equivalent to Java abstract class)
class Term(object):
    def __init__(self, termType, *args):
        self.termType = termType
        self.data = args

    # checks if a member of the tree is equivalent to a vairable. any lambda term will inherit false
    def same(self, other):
        return False

    # abstract placeholder method
    def replace(self, var, new):
        return self.copy()

    # deep copy
    def dupe(self):
        return Term("None")

    def alphaEquivalent(self, other, data=dict()):
        return False

    # checks if two trees have the same structure (branches and leafs)
    def __eq__(self, other):
        if len(self.data) != len(other.data):
            return False
        return all([self.data[i] == other.data[i] for i in range(len(self.data))])

class Variable(Term):
    def __init__(self, name, operand=[], free=True):
        self.name = name
        self.operand = operand
        self.free = free
        # unpack the operand
        super().__init__("Variable", *self.operand, self.free)

    def same(self, other):
        if not isinstance(other, Variable):
            return False
        return self.name == other.name

    def replace(self, var, new):
        if self.same(var):
            ok = new.dupe()
            ok.operand = [o.replace(var, new) for o in ok.operand] + [o.replace(var, new) for o in self.operand]
            return ok 
        return Variable(self.name, [o.replace(var, new) for o in self.operand], self.free)

    def alphaEquivalent(self, other, data=dict()):
        if self.termType != other.termType:
            return False
        if len(self.operand) != len(other.operand):
            return False
        if self.name in data:
            if data[self.name] != other.name:
                return False
            return all([self.operand[i].alphaEquivalent(other.operand[i], data=data) for i in range(len(self.operand))])
        data[self.name] = other.name
        return all([self.operand[i].alphaEquivalent(other.operand[i], data=data) for i in range(len(self.operand))])
    
    def dupe(self):
        return Variable(self.name, [o.dupe() for o in self.operand], self.free)
    
    def __repr__(self):
        if self.operand == []:
            return self.name
        return f'{self.name} {" ".join(["("+i.__repr__()+")" for i in self.operand])}'

# there will be a process for converting Node -> Lambda
class Lambda(Term): # UNCURRIED! add curry support?
    def __init__(self, variable, expression, operand=[]):
        self.variable = variable # must be a final variable token
        self.expression = expression # could be another lambda term
        self.operand = operand # a list of variables and lambda terms
        # ^^^ bring back eval?
        super().__init__("Lambda", self.expression, *self.operand)

    # need to change variable names in different contexts
    # for now: AVOID NAMING TWO VARIABLES THE SAME
    def replace(self, var, new):
        return Lambda(self.variable.dupe(), self.expression.replace(var, new), [o.replace(var, new) for o in self.operand])

    # reduction returns a new lambda instance
    def betaReduce(self):
        if len(self.operand) == 0:
            return self.dupe()
        if len(self.operand) == 1:
            return self.expression.replace(self.variable, self.operand[0])
        ok = self.expression.replace(self.variable, self.operand[0])
        ok.operand += [o.dupe() for o in self.operand[1:]]
        return ok

    def dupe(self):
        return Lambda(self.variable.dupe(), self.expression.dupe(), [o.dupe() for o in self.operand])

    def alphaEquivalent(self, other, data=dict()):
        if self.termType != other.termType:
            return False
        if len(self.operand) != len(other.operand):
            return False
        data[self.variable.name] = other.variable.name
        return self.expression.alphaEquivalent(other.expression, data=data) and all([self.operand[i].alphaEquivalent(other.operand[i], data=data) for i in range(len(self.operand))])

    def operate(self, nOperand):
        ok = self.dupe()
        ok.operand = nOperand
        return ok

    def __repr__(self):
        if self.operand == []:
            return f'lambda {self.variable.__repr__()} . {self.expression.__repr__()}'
        return f'(lambda {self.variable.__repr__()} . {self.expression.__repr__()}) {" ".join(["("+i.__repr__()+")" for i in self.operand])}'

def buildLambdaNode(node):
    ret = None
    if node.data.tokenType == Token.EVAL:
        # im hard coding this sorry
        # -1 for slightly less hard code
        ret = Lambda(buildLambdaNode(node.kids[0].kids[0]), buildLambdaNode(node.kids[0].kids[-1]), [buildLambdaNode(node.kids[1])])
    if node.data.tokenType == Token.LAMBDA:
        # 1 or -1?
        ret = Lambda(buildLambdaNode(node.kids[0]), buildLambdaNode(node.kids[1]), [])
    if node.data.tokenType == Token.VARIABLE:
        ret = Variable(node.data.tokenValue, operand=[buildLambdaNode(nod) for nod in node.kids], free=True) # how to decide freedom?
    return ret

def aggressive_left(t):
    if t.termType != "Lambda": # we would unpack the definition and then some but this is not here yet
        for i in range(t.operand):
            t.operand[i] = aggressive_left(t.operand[i])
        return t 
    if len(t.operand) == 0:
        t.expression = aggressive_left(t.expression)
    else:
        t = t.betaReduce()
        for i in range(t.operand):
            t.operand[i] = aggressive_left(t.operand[i])
    return t # t is lambda

