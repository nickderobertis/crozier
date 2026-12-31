

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetHostedTrialPreflightResponseRequiredClientCapabilities(UniversalBaseModel):
    https_get: bool
    https_post_json: bool
    custom_headers: typing.List[str]
    polling: bool

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
