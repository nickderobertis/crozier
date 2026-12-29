

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiAppUniqueInfoContactInfoSource(enum.StrEnum):
    """
    Where this contact info was retrieved from. Note: only added for Assistant usage, and will not be populated by PAPI. This is due to the coupling between Assistant Proto, and PAPI proto. (//depot/google3/quality/qrewrite/servlets/proto/focus_name.proto)
    """

    SOURCE_UNKNOWN = "SOURCE_UNKNOWN"
    APP_SEARCH = "APP_SEARCH"

    def visit(
        self, source_unknown: typing.Callable[[], T_Result], app_search: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiAppUniqueInfoContactInfoSource.SOURCE_UNKNOWN:
            return source_unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiAppUniqueInfoContactInfoSource.APP_SEARCH:
            return app_search()
