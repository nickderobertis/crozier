

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .admin_api_key_owner import AdminApiKeyOwner


class AdminApiKey(UniversalBaseModel):
    object: typing.Optional[str] = None
    id: typing.Optional[str] = None
    name: typing.Optional[str] = None
    redacted_value: typing.Optional[str] = None
    value: typing.Optional[str] = None
    created_at: typing.Optional[int] = None
    owner: typing.Optional[AdminApiKeyOwner] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
