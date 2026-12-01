class DSLException(Exception):
    def __init__(self, message, line=None, column=None):
        self.line = line
        self.column = column
        if line is not None:
            message = f"línea {line}: {message}"
        super().__init__(message)


class LexicalError(DSLException):
    pass


class SyntaxErrorDSL(DSLException):
    pass


class SemanticError(DSLException):
    pass
