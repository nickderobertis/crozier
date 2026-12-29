

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CloudAccountModelType(enum.StrEnum):
    AWS = "aws"
    GCP = "gcp"

    def visit(self, aws: typing.Callable[[], T_Result], gcp: typing.Callable[[], T_Result]) -> T_Result:
        if self is CloudAccountModelType.AWS:
            return aws()
        if self is CloudAccountModelType.GCP:
            return gcp()
