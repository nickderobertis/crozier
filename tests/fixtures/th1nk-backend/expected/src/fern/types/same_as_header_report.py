

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .position import Position


class SameAsHeaderReport(UniversalBaseModel):
    """
    This report indicates that the specified cell is the same as the header of the column.
    The first row is assumed to be the header.

    The reportType MUST be SAME_AS_HEADER.
    """

    cells: typing.Optional[typing.List[Position]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
