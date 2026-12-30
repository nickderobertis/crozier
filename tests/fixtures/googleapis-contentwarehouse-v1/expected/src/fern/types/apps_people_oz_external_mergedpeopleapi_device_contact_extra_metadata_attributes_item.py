

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadataAttributesItem(enum.StrEnum):
    ATTRIBUTE_UNKNOWN = "ATTRIBUTE_UNKNOWN"
    STARRED = "STARRED"

    def visit(
        self, attribute_unknown: typing.Callable[[], T_Result], starred: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadataAttributesItem.ATTRIBUTE_UNKNOWN:
            return attribute_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiDeviceContactExtraMetadataAttributesItem.STARRED:
            return starred()
