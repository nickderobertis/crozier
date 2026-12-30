

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class DownloadComponentResponse(UniversalBaseModel):
    id: str
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    data: typing.Optional[typing.Dict[str, typing.Any]] = None
    is_component: typing.Optional[bool] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
