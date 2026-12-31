

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AiGatewayModelRow(UniversalBaseModel):
    id: str
    provider: typing.Optional[str] = None
    name: typing.Optional[str] = None
    description: typing.Optional[str] = None
    type: typing.Optional[str] = None
    tags: typing.Optional[typing.List[str]] = None
    is_enabled: typing.Optional[bool] = None
    context_window: typing.Optional[int] = None
    max_tokens: typing.Optional[int] = None
    input_price_per_token: typing.Optional[float] = None
    output_price_per_token: typing.Optional[float] = None
    cache_read_price_per_token: typing.Optional[float] = None
    cache_write_price_per_token: typing.Optional[float] = None
    search_price: typing.Optional[float] = None
    web_search_price: typing.Optional[float] = None
    image_gen_price: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
