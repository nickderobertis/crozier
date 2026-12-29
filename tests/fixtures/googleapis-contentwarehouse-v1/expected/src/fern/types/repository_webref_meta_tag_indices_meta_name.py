

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefMetaTagIndicesMetaName(enum.StrEnum):
    OTHER = "OTHER"
    DESCRIPTION = "DESCRIPTION"
    KEYWORDS = "KEYWORDS"

    def visit(
        self,
        other: typing.Callable[[], T_Result],
        description: typing.Callable[[], T_Result],
        keywords: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefMetaTagIndicesMetaName.OTHER:
            return other()
        if self is RepositoryWebrefMetaTagIndicesMetaName.DESCRIPTION:
            return description()
        if self is RepositoryWebrefMetaTagIndicesMetaName.KEYWORDS:
            return keywords()
