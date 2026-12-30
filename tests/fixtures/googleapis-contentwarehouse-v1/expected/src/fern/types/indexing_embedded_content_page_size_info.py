

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingEmbeddedContentPageSizeInfo(UniversalBaseModel):
    """
    Page download size information.
    """

    num_images: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numImages"),
        pydantic.Field(alias="numImages", description="Images are also resources. num_images <= num_resources."),
    ] = None
    """
    Images are also resources. num_images <= num_resources.
    """

    num_images_with_content: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numImagesWithContent"),
        pydantic.Field(alias="numImagesWithContent", description="Number of images whose crawl status is CONTENT."),
    ] = None
    """
    Number of images whose crawl status is CONTENT.
    """

    num_resources: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numResources"),
        pydantic.Field(alias="numResources", description="Numbers below don't include embedder."),
    ] = None
    """
    Numbers below don't include embedder.
    """

    num_resources_with_content: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="numResourcesWithContent"),
        pydantic.Field(
            alias="numResourcesWithContent", description="Number of resources whose crawl status is CONTENT."
        ),
    ] = None
    """
    Number of resources whose crawl status is CONTENT.
    """

    sum_http_response_length: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="sumHttpResponseLength"),
        pydantic.Field(alias="sumHttpResponseLength", description="Sum of embedder and all referenced resources."),
    ] = None
    """
    Sum of embedder and all referenced resources.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
