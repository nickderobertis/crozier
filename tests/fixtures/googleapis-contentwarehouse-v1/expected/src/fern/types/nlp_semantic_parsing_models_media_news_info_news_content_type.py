

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaNewsInfoNewsContentType(enum.StrEnum):
    """
    Indicates how the type of the news result.
    """

    NEWS_CONTENT_TYPE_UNSPECIFIED = "NEWS_CONTENT_TYPE_UNSPECIFIED"
    AMP_ARTICLE_ONLY = "AMP_ARTICLE_ONLY"

    def visit(
        self,
        news_content_type_unspecified: typing.Callable[[], T_Result],
        amp_article_only: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaNewsInfoNewsContentType.NEWS_CONTENT_TYPE_UNSPECIFIED:
            return news_content_type_unspecified()
        if self is NlpSemanticParsingModelsMediaNewsInfoNewsContentType.AMP_ARTICLE_ONLY:
            return amp_article_only()
