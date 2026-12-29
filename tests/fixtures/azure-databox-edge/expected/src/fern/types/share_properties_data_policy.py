

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SharePropertiesDataPolicy(enum.StrEnum):
    """
    Data policy of the share.
    """

    CLOUD = "Cloud"
    LOCAL = "Local"

    def visit(self, cloud: typing.Callable[[], T_Result], local: typing.Callable[[], T_Result]) -> T_Result:
        if self is SharePropertiesDataPolicy.CLOUD:
            return cloud()
        if self is SharePropertiesDataPolicy.LOCAL:
            return local()
