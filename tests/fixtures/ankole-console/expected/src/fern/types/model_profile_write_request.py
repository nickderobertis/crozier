

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ModelProfileWriteRequest(UniversalBaseModel):
    context_length: typing.Optional[int] = None
    description: typing.Optional[str] = None
    model: typing.Optional[str] = None
    provider_id: typing.Optional[str] = None
    provider_options: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
