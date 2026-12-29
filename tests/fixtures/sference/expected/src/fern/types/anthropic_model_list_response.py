

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .anthropic_model_item_response import AnthropicModelItemResponse


class AnthropicModelListResponse(UniversalBaseModel):
    data: typing.List[AnthropicModelItemResponse]
    first_id: str
    has_more: typing.Optional[bool] = None
    last_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
