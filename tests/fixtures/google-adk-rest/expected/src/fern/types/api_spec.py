

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ApiSpec(enum.StrEnum):
    """
    The API spec that the external API implements.

    This enum is not supported in Gemini API.
    """

    API_SPEC_UNSPECIFIED = "API_SPEC_UNSPECIFIED"
    SIMPLE_SEARCH = "SIMPLE_SEARCH"
    ELASTIC_SEARCH = "ELASTIC_SEARCH"

    def visit(
        self,
        api_spec_unspecified: typing.Callable[[], T_Result],
        simple_search: typing.Callable[[], T_Result],
        elastic_search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ApiSpec.API_SPEC_UNSPECIFIED:
            return api_spec_unspecified()
        if self is ApiSpec.SIMPLE_SEARCH:
            return simple_search()
        if self is ApiSpec.ELASTIC_SEARCH:
            return elastic_search()
