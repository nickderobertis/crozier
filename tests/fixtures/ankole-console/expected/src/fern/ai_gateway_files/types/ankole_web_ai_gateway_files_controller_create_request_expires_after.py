

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ankole_web_ai_gateway_files_controller_create_request_expires_after_anchor import (
    AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor,
)


class AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfter(UniversalBaseModel):
    anchor: AnkoleWebAiGatewayFilesControllerCreateRequestExpiresAfterAnchor
    seconds: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
