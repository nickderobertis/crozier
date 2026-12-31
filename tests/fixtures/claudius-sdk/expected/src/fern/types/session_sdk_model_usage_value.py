

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SessionSdkModelUsageValue(UniversalBaseModel):
    input_tokens: typing_extensions.Annotated[
        float, FieldMetadata(alias="inputTokens"), pydantic.Field(alias="inputTokens")
    ]
    output_tokens: typing_extensions.Annotated[
        float, FieldMetadata(alias="outputTokens"), pydantic.Field(alias="outputTokens")
    ]
    cache_read_input_tokens: typing_extensions.Annotated[
        float, FieldMetadata(alias="cacheReadInputTokens"), pydantic.Field(alias="cacheReadInputTokens")
    ]
    cache_creation_input_tokens: typing_extensions.Annotated[
        float, FieldMetadata(alias="cacheCreationInputTokens"), pydantic.Field(alias="cacheCreationInputTokens")
    ]
    web_search_requests: typing_extensions.Annotated[
        float, FieldMetadata(alias="webSearchRequests"), pydantic.Field(alias="webSearchRequests")
    ]
    cost_usd: typing_extensions.Annotated[float, FieldMetadata(alias="costUSD"), pydantic.Field(alias="costUSD")]
    context_window: typing_extensions.Annotated[
        float, FieldMetadata(alias="contextWindow"), pydantic.Field(alias="contextWindow")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
