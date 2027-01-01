

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType(enum.StrEnum):
    PRODUCTION = "PRODUCTION"
    SANDBOX = "SANDBOX"

    def visit(self, production: typing.Callable[[], T_Result], sandbox: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType.PRODUCTION:
            return production()
        if self is PostApplicationsApplicationIdApiKeysKeyTypeGenerateRequestKeyType.SANDBOX:
            return sandbox()
