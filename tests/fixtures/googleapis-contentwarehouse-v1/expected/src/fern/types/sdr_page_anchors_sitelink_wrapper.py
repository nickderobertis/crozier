

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .sdr_embedding import SdrEmbedding


class SdrPageAnchorsSitelinkWrapper(UniversalBaseModel):
    """
    This wrapper is used for passing in additional information to generate embeddings in Goldmine.
    """

    abbreviated_heading_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="abbreviatedHeadingText"),
        pydantic.Field(alias="abbreviatedHeadingText"),
    ] = None
    abbrv_embedding: typing_extensions.Annotated[
        typing.Optional[SdrEmbedding], FieldMetadata(alias="abbrvEmbedding"), pydantic.Field(alias="abbrvEmbedding")
    ] = None
    heading_embedding: typing_extensions.Annotated[
        typing.Optional[SdrEmbedding], FieldMetadata(alias="headingEmbedding"), pydantic.Field(alias="headingEmbedding")
    ] = None
    normalized_heading_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="normalizedHeadingText"),
        pydantic.Field(alias="normalizedHeadingText"),
    ] = None
    passage_embedding: typing_extensions.Annotated[
        typing.Optional[SdrEmbedding], FieldMetadata(alias="passageEmbedding"), pydantic.Field(alias="passageEmbedding")
    ] = None
    passage_text: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="passageText"), pydantic.Field(alias="passageText")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
