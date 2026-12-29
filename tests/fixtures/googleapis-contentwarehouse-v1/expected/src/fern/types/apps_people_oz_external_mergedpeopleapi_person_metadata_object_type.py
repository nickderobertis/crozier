

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPersonMetadataObjectType(enum.StrEnum):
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
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataObjectType.OBJECT_TYPE_UNKNOWN:
            return object_type_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataObjectType.PERSON:
            return person()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataObjectType.PAGE:
            return page()
