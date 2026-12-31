

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RouteMigrationManifestRoutesItemTargetOwner(enum.StrEnum):
    RUST_BACKEND = "rust-backend"
    TANSTACK_START = "tanstack-start"

    def visit(
        self, rust_backend: typing.Callable[[], T_Result], tanstack_start: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is RouteMigrationManifestRoutesItemTargetOwner.RUST_BACKEND:
            return rust_backend()
        if self is RouteMigrationManifestRoutesItemTargetOwner.TANSTACK_START:
            return tanstack_start()
