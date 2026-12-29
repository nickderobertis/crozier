

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ankole_web_ai_gateway_files_controller_delete_response_object import (
    AnkoleWebAiGatewayFilesControllerDeleteResponseObject,
)


class AnkoleWebAiGatewayFilesControllerDeleteResponse(UniversalBaseModel):
    deleted: bool
    id: str
    object: AnkoleWebAiGatewayFilesControllerDeleteResponseObject

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
