

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WhitelistPolicyEnum(enum.StrEnum):
    """
    * `default` - Default (Owner or Org Members)
    * `manual` - Allowed Contacts List
    """

    DEFAULT = "default"
    MANUAL = "manual"

    def visit(self, default: typing.Callable[[], T_Result], manual: typing.Callable[[], T_Result]) -> T_Result:
        if self is WhitelistPolicyEnum.DEFAULT:
            return default()
        if self is WhitelistPolicyEnum.MANUAL:
            return manual()
