

import typing

from .ai_gateway_model_row import AiGatewayModelRow
from .ai_models_paginated_response import AiModelsPaginatedResponse

GetApiV1InfrastructureAiModelsResponse = typing.Union[typing.List[AiGatewayModelRow], AiModelsPaginatedResponse]
