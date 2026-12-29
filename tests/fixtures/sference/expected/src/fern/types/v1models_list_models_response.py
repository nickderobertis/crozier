

import typing

from .anthropic_model_list_response import AnthropicModelListResponse
from .v1model_list_response import V1ModelListResponse

V1ModelsListModelsResponse = typing.Union[V1ModelListResponse, AnthropicModelListResponse]
