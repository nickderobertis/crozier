

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ai_gateway_model_row import AiGatewayModelRow
from .ai_models_paginated_response_pagination import AiModelsPaginatedResponsePagination


class AiModelsPaginatedResponse(UniversalBaseModel):
    data: typing.List[AiGatewayModelRow]
    pagination: AiModelsPaginatedResponsePagination

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
