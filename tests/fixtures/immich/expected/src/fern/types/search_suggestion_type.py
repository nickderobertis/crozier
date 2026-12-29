

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchSuggestionType(enum.StrEnum):
    """
    Suggestion type
    """

    COUNTRY = "country"
    STATE = "state"
    CITY = "city"
    CAMERA_MAKE = "camera-make"
    CAMERA_MODEL = "camera-model"
    CAMERA_LENS_MODEL = "camera-lens-model"

    def visit(
        self,
        country: typing.Callable[[], T_Result],
        state: typing.Callable[[], T_Result],
        city: typing.Callable[[], T_Result],
        camera_make: typing.Callable[[], T_Result],
        camera_model: typing.Callable[[], T_Result],
        camera_lens_model: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SearchSuggestionType.COUNTRY:
            return country()
        if self is SearchSuggestionType.STATE:
            return state()
        if self is SearchSuggestionType.CITY:
            return city()
        if self is SearchSuggestionType.CAMERA_MAKE:
            return camera_make()
        if self is SearchSuggestionType.CAMERA_MODEL:
            return camera_model()
        if self is SearchSuggestionType.CAMERA_LENS_MODEL:
            return camera_lens_model()
