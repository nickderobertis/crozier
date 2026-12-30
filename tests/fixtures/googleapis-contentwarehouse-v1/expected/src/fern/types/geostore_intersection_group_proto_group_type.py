

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GeostoreIntersectionGroupProtoGroupType(enum.StrEnum):
    GROUP_ARTIFACT = "GROUP_ARTIFACT"
    GROUP_LOGICAL = "GROUP_LOGICAL"

    def visit(
        self, group_artifact: typing.Callable[[], T_Result], group_logical: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GeostoreIntersectionGroupProtoGroupType.GROUP_ARTIFACT:
            return group_artifact()
        if self is GeostoreIntersectionGroupProtoGroupType.GROUP_LOGICAL:
            return group_logical()
