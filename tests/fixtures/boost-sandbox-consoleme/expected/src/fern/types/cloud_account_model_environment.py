

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudAccountModelEnvironment(enum.StrEnum):
    PROD = "prod"
    TEST = "test"

    def visit(self, prod: typing.Callable[[], T_Result], test: typing.Callable[[], T_Result]) -> T_Result:
        if self is CloudAccountModelEnvironment.PROD:
            return prod()
        if self is CloudAccountModelEnvironment.TEST:
            return test()
