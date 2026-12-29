

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreFeatureMetadataProtoBulkUpdatable(enum.StrEnum):
    """
    This field indicates whether the feature is subject to bulk updates. Caution must be exercised while editing such features since the changes made by the edits will be overwritten by the bulk update (if the feature is bulk updated). See go/mapfacts-abu for more information.
    """

    NOT_BULK_UPDATABLE = "NOT_BULK_UPDATABLE"
    BULK_UPDATABLE = "BULK_UPDATABLE"

    def visit(
        self, not_bulk_updatable: typing.Callable[[], T_Result], bulk_updatable: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreFeatureMetadataProtoBulkUpdatable.NOT_BULK_UPDATABLE:
            return not_bulk_updatable()
        if self is GeostoreFeatureMetadataProtoBulkUpdatable.BULK_UPDATABLE:
            return bulk_updatable()
