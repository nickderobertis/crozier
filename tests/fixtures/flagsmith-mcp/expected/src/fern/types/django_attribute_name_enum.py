

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DjangoAttributeNameEnum(enum.StrEnum):
    """
    * `email` - Email
    * `first_name` - First / Given name
    * `last_name` - Last name / Surname
    * `groups` - Groups
    """

    EMAIL = "email"
    FIRST_NAME = "first_name"
    LAST_NAME = "last_name"
    GROUPS = "groups"

    def visit(
        self,
        email: typing.Callable[[], T_Result],
        first_name: typing.Callable[[], T_Result],
        last_name: typing.Callable[[], T_Result],
        groups: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DjangoAttributeNameEnum.EMAIL:
            return email()
        if self is DjangoAttributeNameEnum.FIRST_NAME:
            return first_name()
        if self is DjangoAttributeNameEnum.LAST_NAME:
            return last_name()
        if self is DjangoAttributeNameEnum.GROUPS:
            return groups()
