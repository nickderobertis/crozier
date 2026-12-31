

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class ProviderSafeguardStatusResponse(UniversalBaseModel):
    policy: typing.Dict[str, typing.Any]
    usage: typing.Dict[str, typing.Any]
    paused: bool
    pause_reason: typing.Optional[str] = None
    remaining: typing.Dict[str, typing.Any]
    active_deals: int
    storage: typing.Optional[typing.Dict[str, typing.Any]] = None
    requests: typing.Optional[typing.Dict[str, typing.Any]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
