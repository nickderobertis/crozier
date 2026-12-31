

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RemoteFunctionConfigType(enum.StrEnum):
    """
    The remote function's type.
    """

    EMBEDDED = "Embedded"
    AWS_LAMBDA = "AWSLambda"
    HTTP = "Http"

    def visit(
        self,
        embedded: typing.Callable[[], T_Result],
        aws_lambda: typing.Callable[[], T_Result],
        http: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RemoteFunctionConfigType.EMBEDDED:
            return embedded()
        if self is RemoteFunctionConfigType.AWS_LAMBDA:
            return aws_lambda()
        if self is RemoteFunctionConfigType.HTTP:
            return http()
