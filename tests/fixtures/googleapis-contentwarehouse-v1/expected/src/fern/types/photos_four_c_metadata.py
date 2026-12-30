

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PhotosFourCMetadata(UniversalBaseModel):
    caption: typing.Optional[str] = None
    copyright: typing.Optional[str] = None
    creator: typing.Optional[typing.List[str]] = None
    credit: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
