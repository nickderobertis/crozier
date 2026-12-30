

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefExtraMetadataSpecialEntityType(enum.StrEnum):
    """
    # LINT.ThenChange( //depot/google3/repository/webref/evaluation/query/metrics/util.cc)
    """

    UNDEFINED = "UNDEFINED"
    COLLECTION = "COLLECTION"
    DATETIME = "DATETIME"
    MRF = "MRF"
    SHOPPING_CATALOG_TOKEN = "SHOPPING_CATALOG_TOKEN"
    LIGHTWEIGHT_TOKEN = "LIGHTWEIGHT_TOKEN"

    def visit(
        self,
        undefined: typing.Callable[[], T_Result],
        collection: typing.Callable[[], T_Result],
        datetime: typing.Callable[[], T_Result],
        mrf: typing.Callable[[], T_Result],
        shopping_catalog_token: typing.Callable[[], T_Result],
        lightweight_token: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefExtraMetadataSpecialEntityType.UNDEFINED:
            return undefined()
        if self is RepositoryWebrefExtraMetadataSpecialEntityType.COLLECTION:
            return collection()
        if self is RepositoryWebrefExtraMetadataSpecialEntityType.DATETIME:
            return datetime()
        if self is RepositoryWebrefExtraMetadataSpecialEntityType.MRF:
            return mrf()
        if self is RepositoryWebrefExtraMetadataSpecialEntityType.SHOPPING_CATALOG_TOKEN:
            return shopping_catalog_token()
        if self is RepositoryWebrefExtraMetadataSpecialEntityType.LIGHTWEIGHT_TOKEN:
            return lightweight_token()
