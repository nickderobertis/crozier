

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrganizationObject(enum.StrEnum):
    ORGANIZATION = "organization"

    def visit(self, organization: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrganizationObject.ORGANIZATION:
            return organization()
