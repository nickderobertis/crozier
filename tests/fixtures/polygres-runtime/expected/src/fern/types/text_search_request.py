

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class TextSearchRequest(UniversalBaseModel):
    config: str
    cursor: typing.Optional[str] = None
    filters: typing.Optional[typing.Dict[str, typing.Any]] = None
    limit: typing.Optional[int] = None
    query: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
