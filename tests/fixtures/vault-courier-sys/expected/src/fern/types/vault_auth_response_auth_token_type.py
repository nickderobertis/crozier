

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VaultAuthResponseAuthTokenType(enum.StrEnum):
    BATCH = "batch"
    SERVICE = "service"
    DEFAULT = "default"
    DEFAULT_SERVICE = "default-service"
    DEFAULT_BATCH = "default-batch"

    def visit(
        self,
        batch: typing.Callable[[], T_Result],
        service: typing.Callable[[], T_Result],
        default: typing.Callable[[], T_Result],
        default_service: typing.Callable[[], T_Result],
        default_batch: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VaultAuthResponseAuthTokenType.BATCH:
            return batch()
        if self is VaultAuthResponseAuthTokenType.SERVICE:
            return service()
        if self is VaultAuthResponseAuthTokenType.DEFAULT:
            return default()
        if self is VaultAuthResponseAuthTokenType.DEFAULT_SERVICE:
            return default_service()
        if self is VaultAuthResponseAuthTokenType.DEFAULT_BATCH:
            return default_batch()
