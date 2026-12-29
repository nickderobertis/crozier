

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GroundingChunkMapsPlaceAnswerSourcesAuthorAttribution(UniversalBaseModel):
    """
    Author attribution for a photo or review.
    """

    display_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="displayName"),
        pydantic.Field(alias="displayName", description="Name of the author of the Photo or Review."),
    ] = None
    """
    Name of the author of the Photo or Review.
    """

    photo_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="photoUri"),
        pydantic.Field(alias="photoUri", description="Profile photo URI of the author of the Photo or Review."),
    ] = None
    """
    Profile photo URI of the author of the Photo or Review.
    """

    uri: typing.Optional[str] = pydantic.Field(default=None)
    """
    URI of the author of the Photo or Review.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
