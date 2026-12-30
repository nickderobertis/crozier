

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IndexingPrivacyAccessAccessRequirementsRestrictionCategoriesItem(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    CHILD_SAFETY_CONTENT = "CHILD_SAFETY_CONTENT"

    def visit(
        self, unspecified: typing.Callable[[], T_Result], child_safety_content: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is IndexingPrivacyAccessAccessRequirementsRestrictionCategoriesItem.UNSPECIFIED:
            return unspecified()
        if self is IndexingPrivacyAccessAccessRequirementsRestrictionCategoriesItem.CHILD_SAFETY_CONTENT:
            return child_safety_content()
