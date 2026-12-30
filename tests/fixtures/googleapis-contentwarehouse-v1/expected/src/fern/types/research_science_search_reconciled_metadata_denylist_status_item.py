

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchReconciledMetadataDenylistStatusItem(enum.StrEnum):
    UNKNOWN_STATUS = "UNKNOWN_STATUS"
    FILE_NAME = "FILE_NAME"
    NO_DESCRIPTION = "NO_DESCRIPTION"
    DENYLIST_REGEX_MATCH = "DENYLIST_REGEX_MATCH"
    DENYLIST_NAME_MATCH = "DENYLIST_NAME_MATCH"
    NAME_SIZE_OUT_OF_BOUNDS = "NAME_SIZE_OUT_OF_BOUNDS"
    DESCRIPTION_TOO_SHORT = "DESCRIPTION_TOO_SHORT"
    NOT_IN_CATALOG_FOR_DOMAIN = "NOT_IN_CATALOG_FOR_DOMAIN"
    MIRRORS_POPULAR_DATASET = "MIRRORS_POPULAR_DATASET"

    def visit(
        self,
        unknown_status: typing.Callable[[], T_Result],
        file_name: typing.Callable[[], T_Result],
        no_description: typing.Callable[[], T_Result],
        denylist_regex_match: typing.Callable[[], T_Result],
        denylist_name_match: typing.Callable[[], T_Result],
        name_size_out_of_bounds: typing.Callable[[], T_Result],
        description_too_short: typing.Callable[[], T_Result],
        not_in_catalog_for_domain: typing.Callable[[], T_Result],
        mirrors_popular_dataset: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchReconciledMetadataDenylistStatusItem.UNKNOWN_STATUS:
            return unknown_status()
        if self is ResearchScienceSearchReconciledMetadataDenylistStatusItem.FILE_NAME:
            return file_name()
        if self is ResearchScienceSearchReconciledMetadataDenylistStatusItem.NO_DESCRIPTION:
            return no_description()
        if self is ResearchScienceSearchReconciledMetadataDenylistStatusItem.DENYLIST_REGEX_MATCH:
            return denylist_regex_match()
        if self is ResearchScienceSearchReconciledMetadataDenylistStatusItem.DENYLIST_NAME_MATCH:
            return denylist_name_match()
        if self is ResearchScienceSearchReconciledMetadataDenylistStatusItem.NAME_SIZE_OUT_OF_BOUNDS:
            return name_size_out_of_bounds()
        if self is ResearchScienceSearchReconciledMetadataDenylistStatusItem.DESCRIPTION_TOO_SHORT:
            return description_too_short()
        if self is ResearchScienceSearchReconciledMetadataDenylistStatusItem.NOT_IN_CATALOG_FOR_DOMAIN:
            return not_in_catalog_for_domain()
        if self is ResearchScienceSearchReconciledMetadataDenylistStatusItem.MIRRORS_POPULAR_DATASET:
            return mirrors_popular_dataset()
