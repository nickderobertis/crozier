

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TablePage(UniversalBaseModel):
    """
    A table page whose complete compact JSON response is limited to 8 MiB. Each cell is limited to 16 KiB of UTF-8 data; row, column, and cell maxima are subordinate to the aggregate response limit.
    """

    columns: typing.List[str]
    rows: typing.List[typing.List[str]]
    offset: int
    limit: int
    has_more: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
