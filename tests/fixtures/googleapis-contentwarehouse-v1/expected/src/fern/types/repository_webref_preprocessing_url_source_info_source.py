

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RepositoryWebrefPreprocessingUrlSourceInfoSource(enum.StrEnum):
    SOURCE_UNKNOWN = "SOURCE_UNKNOWN"
    KG = "KG"
    KG_TRUSTED = "KG_TRUSTED"
    WIKIJOIN = "WIKIJOIN"
    PRODUCT_OFFER = "PRODUCT_OFFER"
    OYSTER_FEATURE = "OYSTER_FEATURE"
    MINED_REFERENCE_PAGE = "MINED_REFERENCE_PAGE"
    WEBREF_YEAR = "WEBREF_YEAR"
    LYRICS_REFERENCE_PAGE = "LYRICS_REFERENCE_PAGE"
    KG_WEAK_DATA = "KG_WEAK_DATA"
    RELATED_PAGE = "RELATED_PAGE"
    MINED_RELATED_PAGE = "MINED_RELATED_PAGE"
    KG_SOCIAL_PROFILE = "KG_SOCIAL_PROFILE"
    DEEP_LINK = "DEEP_LINK"

    def visit(
        self,
        source_unknown: typing.Callable[[], T_Result],
        kg: typing.Callable[[], T_Result],
        kg_trusted: typing.Callable[[], T_Result],
        wikijoin: typing.Callable[[], T_Result],
        product_offer: typing.Callable[[], T_Result],
        oyster_feature: typing.Callable[[], T_Result],
        mined_reference_page: typing.Callable[[], T_Result],
        webref_year: typing.Callable[[], T_Result],
        lyrics_reference_page: typing.Callable[[], T_Result],
        kg_weak_data: typing.Callable[[], T_Result],
        related_page: typing.Callable[[], T_Result],
        mined_related_page: typing.Callable[[], T_Result],
        kg_social_profile: typing.Callable[[], T_Result],
        deep_link: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.SOURCE_UNKNOWN:
            return source_unknown()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.KG:
            return kg()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.KG_TRUSTED:
            return kg_trusted()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.WIKIJOIN:
            return wikijoin()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.PRODUCT_OFFER:
            return product_offer()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.OYSTER_FEATURE:
            return oyster_feature()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.MINED_REFERENCE_PAGE:
            return mined_reference_page()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.WEBREF_YEAR:
            return webref_year()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.LYRICS_REFERENCE_PAGE:
            return lyrics_reference_page()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.KG_WEAK_DATA:
            return kg_weak_data()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.RELATED_PAGE:
            return related_page()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.MINED_RELATED_PAGE:
            return mined_related_page()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.KG_SOCIAL_PROFILE:
            return kg_social_profile()
        if self is RepositoryWebrefPreprocessingUrlSourceInfoSource.DEEP_LINK:
            return deep_link()
