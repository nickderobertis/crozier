

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataVisibility(enum.StrEnum):
    """
    Currently, only people.get may set this value
    """

    VISIBILITY_UNKNOWN = "VISIBILITY_UNKNOWN"
    PUBLIC = "PUBLIC"
    USER = "USER"

    def visit(
        self,
        visibility_unknown: typing.Callable[[], T_Result],
        public: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataVisibility.VISIBILITY_UNKNOWN:
            return visibility_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataVisibility.PUBLIC:
            return public()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadataVisibility.USER:
            return user()
