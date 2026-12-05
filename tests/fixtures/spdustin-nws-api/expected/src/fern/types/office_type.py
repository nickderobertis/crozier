

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OfficeType(enum.StrEnum):
    GOVERNMENT_ORGANIZATION = "GovernmentOrganization"

    def visit(self, government_organization: typing.Callable[[], T_Result]) -> T_Result:
        if self is OfficeType.GOVERNMENT_ORGANIZATION:
            return government_organization()
