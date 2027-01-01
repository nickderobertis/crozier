

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MergeableColumnsReport(UniversalBaseModel):
    """
    This report indicates that the specified columns are mergeable.
    This is report is generated if a tuple of columns have entries where other columns in the tuple are empty.

    The reportType MUST be MERGEABLE_COLUMNS.
    """

    mergeables: typing.Optional[typing.List[int]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
