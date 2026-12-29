

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoObjectType(enum.StrEnum):
    """
    DEPRECATED.
    """

    OBJECT_TYPE_UNKNOWN = "OBJECT_TYPE_UNKNOWN"
    PERSON = "PERSON"
    PAGE = "PAGE"

    def visit(
        self,
        object_type_unknown: typing.Callable[[], T_Result],
        person: typing.Callable[[], T_Result],
        page: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoObjectType.OBJECT_TYPE_UNKNOWN:
            return object_type_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoObjectType.PERSON:
            return person()
        if self is AppsPeopleOzExternalMergedpeopleapiReadOnlyProfileInfoObjectType.PAGE:
            return page()
