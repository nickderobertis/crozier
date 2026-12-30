

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ankole_web_ai_gateway_files_controller_show_response_object import (
    AnkoleWebAiGatewayFilesControllerShowResponseObject,
)
from .ankole_web_ai_gateway_files_controller_show_response_purpose import (
    AnkoleWebAiGatewayFilesControllerShowResponsePurpose,
)
from .ankole_web_ai_gateway_files_controller_show_response_status import (
    AnkoleWebAiGatewayFilesControllerShowResponseStatus,
)


class AnkoleWebAiGatewayFilesControllerShowResponse(UniversalBaseModel):
    bytes: int
    created_at: int
    expires_at: typing.Optional[int] = None
    filename: str
    id: str
    object: AnkoleWebAiGatewayFilesControllerShowResponseObject
    purpose: AnkoleWebAiGatewayFilesControllerShowResponsePurpose
    status: AnkoleWebAiGatewayFilesControllerShowResponseStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
