

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiPersonMetadataCustomResponseMaskingType(enum.StrEnum):
    """
    DEPRECATED. Customized masking of the response similar to the legacy People2RequestMask People2Params request message. NOTE: This param is inherently client-specific, limited to specific legacy clients, and not open to new usage. NOTE: Effects may be applied to a subset of people in the response.
    """

    UNKNOWN = "UNKNOWN"
    NONE = "NONE"
    MENAGERIE = "MENAGERIE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        none: typing.Callable[[], T_Result],
        menagerie: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataCustomResponseMaskingType.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataCustomResponseMaskingType.NONE:
            return none()
        if self is AppsPeopleOzExternalMergedpeopleapiPersonMetadataCustomResponseMaskingType.MENAGERIE:
            return menagerie()
