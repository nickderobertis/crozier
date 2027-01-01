

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApplicationsApplicationIdKeysKeyTypeRequestKeyType(enum.StrEnum):
    PRODUCTION = "PRODUCTION"
    SANDBOX = "SANDBOX"

    def visit(self, production: typing.Callable[[], T_Result], sandbox: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetApplicationsApplicationIdKeysKeyTypeRequestKeyType.PRODUCTION:
            return production()
        if self is GetApplicationsApplicationIdKeysKeyTypeRequestKeyType.SANDBOX:
            return sandbox()
