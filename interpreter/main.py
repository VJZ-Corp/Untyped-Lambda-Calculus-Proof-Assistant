"""
Prototype Interpreter
"""

class LambdaCalculator(object):
    def __init__(self, statement):
        self.statement = statement 

    """
    Beta Reduction
    """
    def reduce(self, target, instance=1):
        pass 

    """
    Alpha Conversion
    """
    def conversion(self, before, after):
        self.statement = self.statement.replace(before, after)

class Parser(object):
    pass

def main():
    pass 

if __name__ == "__main__":
    main()
