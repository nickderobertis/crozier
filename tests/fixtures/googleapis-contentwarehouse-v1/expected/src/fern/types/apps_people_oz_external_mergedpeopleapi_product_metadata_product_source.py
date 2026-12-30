

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiProductMetadataProductSource(enum.StrEnum):
    PRODUCT_SOURCE_UNKNOWN = "PRODUCT_SOURCE_UNKNOWN"
    PRODUCT_SOURCE_DEFAULT = "PRODUCT_SOURCE_DEFAULT"
    PRODUCT_SOURCE_ASSISTANT = "PRODUCT_SOURCE_ASSISTANT"
    PRODUCT_SOURCE_JANATA = "PRODUCT_SOURCE_JANATA"
    PRODUCT_SOURCE_SPEED_DIAL = "PRODUCT_SOURCE_SPEED_DIAL"

    def visit(
        self,
        product_source_unknown: typing.Callable[[], T_Result],
        product_source_default: typing.Callable[[], T_Result],
        product_source_assistant: typing.Callable[[], T_Result],
        product_source_janata: typing.Callable[[], T_Result],
        product_source_speed_dial: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiProductMetadataProductSource.PRODUCT_SOURCE_UNKNOWN:
            return product_source_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiProductMetadataProductSource.PRODUCT_SOURCE_DEFAULT:
            return product_source_default()
        if self is AppsPeopleOzExternalMergedpeopleapiProductMetadataProductSource.PRODUCT_SOURCE_ASSISTANT:
            return product_source_assistant()
        if self is AppsPeopleOzExternalMergedpeopleapiProductMetadataProductSource.PRODUCT_SOURCE_JANATA:
            return product_source_janata()
        if self is AppsPeopleOzExternalMergedpeopleapiProductMetadataProductSource.PRODUCT_SOURCE_SPEED_DIAL:
            return product_source_speed_dial()
