

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageRepositoryVenomStatusReason(enum.StrEnum):
    NONE = "NONE"
    INVALID = "INVALID"
    WRONG_CRITERIA = "WRONG_CRITERIA"
    DISABLED = "DISABLED"
    FAILED_INSERTION = "FAILED_INSERTION"
    INSERTION_SKIPPED = "INSERTION_SKIPPED"
    FAILED_DELETION = "FAILED_DELETION"
    INCOMPLETE_DOWNLOAD = "INCOMPLETE_DOWNLOAD"
    FILTERED = "FILTERED"
    NOT_FOUND = "NOT_FOUND"
    INSERTION_ATTEMPTS_EXCEEDED = "INSERTION_ATTEMPTS_EXCEEDED"
    ASSET_ALREADY_EXISTS = "ASSET_ALREADY_EXISTS"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
        wrong_criteria: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
        failed_insertion: typing.Callable[[], T_Result],
        insertion_skipped: typing.Callable[[], T_Result],
        failed_deletion: typing.Callable[[], T_Result],
        incomplete_download: typing.Callable[[], T_Result],
        filtered: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        insertion_attempts_exceeded: typing.Callable[[], T_Result],
        asset_already_exists: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageRepositoryVenomStatusReason.NONE:
            return none()
        if self is ImageRepositoryVenomStatusReason.INVALID:
            return invalid()
        if self is ImageRepositoryVenomStatusReason.WRONG_CRITERIA:
            return wrong_criteria()
        if self is ImageRepositoryVenomStatusReason.DISABLED:
            return disabled()
        if self is ImageRepositoryVenomStatusReason.FAILED_INSERTION:
            return failed_insertion()
        if self is ImageRepositoryVenomStatusReason.INSERTION_SKIPPED:
            return insertion_skipped()
        if self is ImageRepositoryVenomStatusReason.FAILED_DELETION:
            return failed_deletion()
        if self is ImageRepositoryVenomStatusReason.INCOMPLETE_DOWNLOAD:
            return incomplete_download()
        if self is ImageRepositoryVenomStatusReason.FILTERED:
            return filtered()
        if self is ImageRepositoryVenomStatusReason.NOT_FOUND:
            return not_found()
        if self is ImageRepositoryVenomStatusReason.INSERTION_ATTEMPTS_EXCEEDED:
            return insertion_attempts_exceeded()
        if self is ImageRepositoryVenomStatusReason.ASSET_ALREADY_EXISTS:
            return asset_already_exists()
