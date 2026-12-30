

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ankole_web_ai_gateway_files_controller_index_response_data_item_object import (
    AnkoleWebAiGatewayFilesControllerIndexResponseDataItemObject,
)
from .ankole_web_ai_gateway_files_controller_index_response_data_item_purpose import (
    AnkoleWebAiGatewayFilesControllerIndexResponseDataItemPurpose,
)
from .ankole_web_ai_gateway_files_controller_index_response_data_item_status import (
    AnkoleWebAiGatewayFilesControllerIndexResponseDataItemStatus,
)


class AnkoleWebAiGatewayFilesControllerIndexResponseDataItem(UniversalBaseModel):
    bytes: int
    created_at: int
    expires_at: typing.Optional[int] = None
    filename: str
    id: str
    object: AnkoleWebAiGatewayFilesControllerIndexResponseDataItemObject
    purpose: AnkoleWebAiGatewayFilesControllerIndexResponseDataItemPurpose
    status: AnkoleWebAiGatewayFilesControllerIndexResponseDataItemStatus

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
