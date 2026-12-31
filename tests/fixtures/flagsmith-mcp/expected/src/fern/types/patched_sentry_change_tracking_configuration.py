

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PatchedSentryChangeTrackingConfiguration(UniversalBaseModel):
    id: typing.Optional[int] = None
    environment: typing.Optional[int] = None
    webhook_url: typing.Optional[str] = None
    secret: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
