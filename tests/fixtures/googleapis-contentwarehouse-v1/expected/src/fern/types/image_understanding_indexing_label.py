

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .image_understanding_indexing_meta_data import ImageUnderstandingIndexingMetaData


class ImageUnderstandingIndexingLabel(UniversalBaseModel):
    """
    A single label with score and meta data.
    """

    canonical_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalText"),
        pydantic.Field(alias="canonicalText", description="Human readable text."),
    ] = None
    """
    Human readable text.
    """

    entity_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="entityId"),
        pydantic.Field(alias="entityId", description="KG entity id."),
    ] = None
    """
    KG entity id.
    """

    meta_data: typing_extensions.Annotated[
        typing.Optional[typing.List[ImageUnderstandingIndexingMetaData]],
        FieldMetadata(alias="metaData"),
        pydantic.Field(alias="metaData", description="Meta data for topicality, visible labels, attribute, etc."),
    ] = None
    """
    Meta data for topicality, visible labels, attribute, etc.
    """

    score: typing.Optional[float] = pydantic.Field(default=None)
    """
    Confidence score.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
