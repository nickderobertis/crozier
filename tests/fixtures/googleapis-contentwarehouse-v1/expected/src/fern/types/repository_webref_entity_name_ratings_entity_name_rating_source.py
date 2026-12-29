

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefEntityNameRatingsEntityNameRatingSource(enum.StrEnum):
    SOURCE_UNSPECIFIED = "SOURCE_UNSPECIFIED"
    SOURCE_REFX = "SOURCE_REFX"
    SOURCE_QAAS = "SOURCE_QAAS"
    SOURCE_SLS = "SOURCE_SLS"

    def visit(
        self,
        source_unspecified: typing.Callable[[], T_Result],
        source_refx: typing.Callable[[], T_Result],
        source_qaas: typing.Callable[[], T_Result],
        source_sls: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefEntityNameRatingsEntityNameRatingSource.SOURCE_UNSPECIFIED:
            return source_unspecified()
        if self is RepositoryWebrefEntityNameRatingsEntityNameRatingSource.SOURCE_REFX:
            return source_refx()
        if self is RepositoryWebrefEntityNameRatingsEntityNameRatingSource.SOURCE_QAAS:
            return source_qaas()
        if self is RepositoryWebrefEntityNameRatingsEntityNameRatingSource.SOURCE_SLS:
            return source_sls()
