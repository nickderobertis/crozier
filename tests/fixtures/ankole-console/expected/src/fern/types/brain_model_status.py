

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .brain_model_status_fallback import BrainModelStatusFallback


class BrainModelStatus(UniversalBaseModel):
    configured: bool
    fallback: typing.Optional[BrainModelStatusFallback] = None
    model: typing.Optional[str] = None
    profile: typing.Optional[str] = None
    profile_error: typing.Optional[str] = None
    provider_available: typing.Optional[bool] = None
    provider_error: typing.Optional[str] = None
    provider_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
