

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .media_modality import MediaModality


class ModalityTokenCount(UniversalBaseModel):
    """
    Represents a breakdown of token usage by modality.

    This message is used in CountTokensResponse and
    GenerateContentResponse.UsageMetadata to provide a detailed view of how many
    tokens are used by each modality (e.g., text, image, video) in a request. This
    is particularly useful for multimodal models, allowing you to track and manage
    token consumption for billing and quota purposes.
    """

    modality: typing.Optional[MediaModality] = pydantic.Field(default=None)
    """
    The modality that this token count applies to.
    """

    token_count: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="tokenCount"),
        pydantic.Field(alias="tokenCount", description="The number of tokens counted for this modality."),
    ] = None
    """
    The number of tokens counted for this modality.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
