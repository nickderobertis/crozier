

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UsageTimeBucketObject(enum.StrEnum):
    BUCKET = "bucket"

    def visit(self, bucket: typing.Callable[[], T_Result]) -> T_Result:
        if self is UsageTimeBucketObject.BUCKET:
            return bucket()
