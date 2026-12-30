

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ankole_web_ai_gateway_files_controller_create_response_object import (
    AnkoleWebAiGatewayFilesControllerCreateResponseObject,
)
from .ankole_web_ai_gateway_files_controller_create_response_purpose import (
    AnkoleWebAiGatewayFilesControllerCreateResponsePurpose,
)
from .ankole_web_ai_gateway_files_controller_create_response_status import (
    AnkoleWebAiGatewayFilesControllerCreateResponseStatus,
)


class AnkoleWebAiGatewayFilesControllerCreateResponse(UniversalBaseModel):
    bytes: int
    created_at: int
    expires_at: typing.Optional[int] = None
    filename: str
    id: str
    object: AnkoleWebAiGatewayFilesControllerCreateResponseObject
    purpose: AnkoleWebAiGatewayFilesControllerCreateResponsePurpose
    status: AnkoleWebAiGatewayFilesControllerCreateResponseStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
