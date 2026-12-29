

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ItemAclAclInheritanceType(enum.StrEnum):
    """
    Sets the type of access rules to apply when an item inherits its ACL from a parent. This should always be set in tandem with the inheritAclFrom field. Also, when the inheritAclFrom field is set, this field should be set to a valid AclInheritanceType.
    """

    NOT_APPLICABLE = "NOT_APPLICABLE"
    CHILD_OVERRIDE = "CHILD_OVERRIDE"
    PARENT_OVERRIDE = "PARENT_OVERRIDE"
    BOTH_PERMIT = "BOTH_PERMIT"

    def visit(
        self,
        not_applicable: typing.Callable[[], T_Result],
        child_override: typing.Callable[[], T_Result],
        parent_override: typing.Callable[[], T_Result],
        both_permit: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ItemAclAclInheritanceType.NOT_APPLICABLE:
            return not_applicable()
        if self is ItemAclAclInheritanceType.CHILD_OVERRIDE:
            return child_override()
        if self is ItemAclAclInheritanceType.PARENT_OVERRIDE:
            return parent_override()
        if self is ItemAclAclInheritanceType.BOTH_PERMIT:
            return both_permit()
