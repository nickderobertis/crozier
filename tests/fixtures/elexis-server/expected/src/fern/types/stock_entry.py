

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class StockEntry(UniversalBaseModel):
    id: typing.Optional[str] = None
    gtin: typing.Optional[str] = None
    label: typing.Optional[str] = None
    current: typing.Optional[int] = None
    min: typing.Optional[int] = None
    max: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
