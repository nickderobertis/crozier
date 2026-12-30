

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CopleySourceTypeMetadataProvenanceCategoryItem(enum.StrEnum):
    PROVENANCE_CATEGORY_UNKNOWN = "PROVENANCE_CATEGORY_UNKNOWN"
    CORE_APPS_DATA = "CORE_APPS_DATA"

    def visit(
        self, provenance_category_unknown: typing.Callable[[], T_Result], core_apps_data: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CopleySourceTypeMetadataProvenanceCategoryItem.PROVENANCE_CATEGORY_UNKNOWN:
            return provenance_category_unknown()
        if self is CopleySourceTypeMetadataProvenanceCategoryItem.CORE_APPS_DATA:
            return core_apps_data()
