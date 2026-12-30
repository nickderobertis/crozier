

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesImageImageSource(enum.StrEnum):
    """
    Indicate the data source where the image is fetched.
    """

    UNKNOWN = "UNKNOWN"
    PLACEHOLDER = "PLACEHOLDER"
    VISUAL_DICT = "VISUAL_DICT"
    LAVD = "LAVD"
    VISUAL_DICT_DEFAULT_LOCALE = "VISUAL_DICT_DEFAULT_LOCALE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        placeholder: typing.Callable[[], T_Result],
        visual_dict: typing.Callable[[], T_Result],
        lavd: typing.Callable[[], T_Result],
        visual_dict_default_locale: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesImageImageSource.UNKNOWN:
            return unknown()
        if self is AssistantApiCoreTypesImageImageSource.PLACEHOLDER:
            return placeholder()
        if self is AssistantApiCoreTypesImageImageSource.VISUAL_DICT:
            return visual_dict()
        if self is AssistantApiCoreTypesImageImageSource.LAVD:
            return lavd()
        if self is AssistantApiCoreTypesImageImageSource.VISUAL_DICT_DEFAULT_LOCALE:
            return visual_dict_default_locale()
