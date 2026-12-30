

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RagRetrievalConfigRankingRankService(UniversalBaseModel):
    """
    Config for Rank Service. This data type is not supported in Gemini API.
    """

    model_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelName"),
        pydantic.Field(
            alias="modelName",
            description="Optional. The model name of the rank service. Format: `semantic-ranker-512@latest`",
        ),
    ] = None
    """
    Optional. The model name of the rank service. Format: `semantic-ranker-512@latest`
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
