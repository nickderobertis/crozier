

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LedgerNumberInformation(UniversalBaseModel):
    bevetel: typing.Optional[str] = None
    vevo: typing.Optional[str] = None
    penztar: typing.Optional[str] = None
    afa: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
