

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2UpdaterStateResponseOneType(enum.StrEnum):
    UNKNOWN = "unknown"
    NOT_EMBEDDED = "not_embedded"
    NOT_DOCKED = "not_docked"
    NOT_WRITABLE = "not_writable"
    NOT_ENOUGH_SPACE = "not_enough_space"
    DOWNLOAD_FAILED = "download_failed"
    NO_MATCHING_BINARY = "no_matching_binary"
    MISSING_MANIFEST = "missing_manifest"
    INVALID_MANIFEST = "invalid_manifest"
    INVALID_CHECKSUM = "invalid_checksum"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        not_embedded: typing.Callable[[], T_Result],
        not_docked: typing.Callable[[], T_Result],
        not_writable: typing.Callable[[], T_Result],
        not_enough_space: typing.Callable[[], T_Result],
        download_failed: typing.Callable[[], T_Result],
        no_matching_binary: typing.Callable[[], T_Result],
        missing_manifest: typing.Callable[[], T_Result],
        invalid_manifest: typing.Callable[[], T_Result],
        invalid_checksum: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetApiV2UpdaterStateResponseOneType.UNKNOWN:
            return unknown()
        if self is GetApiV2UpdaterStateResponseOneType.NOT_EMBEDDED:
            return not_embedded()
        if self is GetApiV2UpdaterStateResponseOneType.NOT_DOCKED:
            return not_docked()
        if self is GetApiV2UpdaterStateResponseOneType.NOT_WRITABLE:
            return not_writable()
        if self is GetApiV2UpdaterStateResponseOneType.NOT_ENOUGH_SPACE:
            return not_enough_space()
        if self is GetApiV2UpdaterStateResponseOneType.DOWNLOAD_FAILED:
            return download_failed()
        if self is GetApiV2UpdaterStateResponseOneType.NO_MATCHING_BINARY:
            return no_matching_binary()
        if self is GetApiV2UpdaterStateResponseOneType.MISSING_MANIFEST:
            return missing_manifest()
        if self is GetApiV2UpdaterStateResponseOneType.INVALID_MANIFEST:
            return invalid_manifest()
        if self is GetApiV2UpdaterStateResponseOneType.INVALID_CHECKSUM:
            return invalid_checksum()
