class Problem(Exception):
    def __init__(self, status: int, code: str, message: str):
        super().__init__(code)
        self.status = status
        self.code = code
        self.message = message


def invalid_provider_response() -> Problem:
    return Problem(502, "invalid_provider_response", "The model returned an invalid result. Please retry.")
