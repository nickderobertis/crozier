

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BucketRoleTypes(enum.StrEnum):
    """
    * `data_writer` - Gives the user permission to read and write data for the bucket. * `data_reader` - Gives the user read-only permission for the bucket.
    """

    DATA_WRITER = "data_writer"
    DATA_READER = "data_reader"

    def visit(self, data_writer: typing.Callable[[], T_Result], data_reader: typing.Callable[[], T_Result]) -> T_Result:
        if self is BucketRoleTypes.DATA_WRITER:
            return data_writer()
        if self is BucketRoleTypes.DATA_READER:
            return data_reader()
