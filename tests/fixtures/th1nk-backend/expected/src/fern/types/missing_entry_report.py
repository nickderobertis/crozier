

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .position import Position


class MissingEntryReport(UniversalBaseModel):
    """
    This report indicates that the specified cell is empty or undefined.
    This is report is generated if other cells in the same row are not empty.

    The reportType MUST be MISSING_ENTRY.
    """

    cells: typing.Optional[typing.List[Position]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
