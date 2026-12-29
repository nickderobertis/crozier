

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectThirdPartyPlatform(enum.StrEnum):
    """
    The third party platform with which the project is intended to be used. When this is set, a project might have special restrictions. This can have a value of "salesforce" but defaults to null. In order to set this field, an account must have the third party platforms feature and be a fullstack project.
    """

    SALESFORCE = "salesforce"

    def visit(self, salesforce: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectThirdPartyPlatform.SALESFORCE:
            return salesforce()
