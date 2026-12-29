

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GroundingChunkImage(UniversalBaseModel):
    """
    An `Image` chunk is a piece of evidence that comes from an image search result.

    It contains the URI of the image search result and the URI of the image. This
    is used to provide the user with a link to the source of the information.
    """

    source_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="sourceUri"),
        pydantic.Field(alias="sourceUri", description="The URI of the image search result page."),
    ] = None
    """
    The URI of the image search result page.
    """

    image_uri: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="imageUri"),
        pydantic.Field(alias="imageUri", description="The URI of the image."),
    ] = None
    """
    The URI of the image.
    """

    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    The title of the image search result page.
    """

    domain: typing.Optional[str] = pydantic.Field(default=None)
    """
    The domain of the image search result page.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
