

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GroundingMetadataSourceFlaggingUri(UniversalBaseModel):
    """
    A URI that can be used to flag a place or review for inappropriate content.

    This is populated only when the grounding source is Google Maps. This data
    type is not supported in Gemini API.
    """

    flag_content_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="flagContentUri"),
        pydantic.Field(alias="flagContentUri", description="The URI that can be used to flag the content."),
    ] = None
    """
    The URI that can be used to flag the content.
    """

    source_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceId"),
        pydantic.Field(alias="sourceId", description="The ID of the place or review."),
    ] = None
    """
    The ID of the place or review.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
