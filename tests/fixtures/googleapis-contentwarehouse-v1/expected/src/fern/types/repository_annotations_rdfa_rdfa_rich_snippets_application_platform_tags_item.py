

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPlatformTagsItem(enum.StrEnum):
    UNKNOWN_BROWSER = "UNKNOWN_BROWSER"
    CHROME = "CHROME"
    FIREFOX = "FIREFOX"

    def visit(
        self,
        unknown_browser: typing.Callable[[], T_Result],
        chrome: typing.Callable[[], T_Result],
        firefox: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPlatformTagsItem.UNKNOWN_BROWSER:
            return unknown_browser()
        if self is RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPlatformTagsItem.CHROME:
            return chrome()
        if self is RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationPlatformTagsItem.FIREFOX:
            return firefox()
