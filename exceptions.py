class InvalidAmountError(Exception):
    """Raised when the amount is zero or negative."""
    pass


class InsufficientBalanceError(Exception):
    """Raised when the account has insufficient balance."""
    pass
