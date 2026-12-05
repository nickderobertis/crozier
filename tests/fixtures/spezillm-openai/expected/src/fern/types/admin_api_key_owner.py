

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AdminApiKeyOwner(UniversalBaseModel):
    type: typing.Optional[str] = None
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    created_at: typing.Optional[int] = None
    role: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
