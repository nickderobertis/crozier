

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .column_type_mismatch import ColumnTypeMismatch


class ColumnTypeMismatchReport(UniversalBaseModel):
    """
    This report indicates that entries in the specified column are not of the same type.
    This excludes the first row as it assumes the first row is a header.

    The reportType MUST be COLUMN_TYPE_MISMATCH.
    """

    mismatches: typing.List[ColumnTypeMismatch]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
