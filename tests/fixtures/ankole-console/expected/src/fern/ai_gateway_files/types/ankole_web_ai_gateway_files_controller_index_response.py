

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ankole_web_ai_gateway_files_controller_index_response_data_item import (
    AnkoleWebAiGatewayFilesControllerIndexResponseDataItem,
)
from .ankole_web_ai_gateway_files_controller_index_response_object import (
    AnkoleWebAiGatewayFilesControllerIndexResponseObject,
)


class AnkoleWebAiGatewayFilesControllerIndexResponse(UniversalBaseModel):
    data: typing.List[AnkoleWebAiGatewayFilesControllerIndexResponseDataItem]
    first_id: typing.Optional[str] = None
    has_more: bool
    last_id: typing.Optional[str] = None
    object: AnkoleWebAiGatewayFilesControllerIndexResponseObject

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
