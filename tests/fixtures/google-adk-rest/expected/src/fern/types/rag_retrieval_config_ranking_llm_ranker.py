

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RagRetrievalConfigRankingLlmRanker(UniversalBaseModel):
    """
    Config for LlmRanker. This data type is not supported in Gemini API.
    """

    model_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelName"),
        pydantic.Field(
            alias="modelName",
            description="Optional. The model name used for ranking. See [Supported models](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models).",
        ),
    ] = None
    """
    Optional. The model name used for ranking. See [Supported models](https://cloud.google.com/vertex-ai/generative-ai/docs/model-reference/inference#supported-models).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
