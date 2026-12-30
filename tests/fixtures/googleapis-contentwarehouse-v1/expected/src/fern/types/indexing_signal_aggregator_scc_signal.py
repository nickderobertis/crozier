

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IndexingSignalAggregatorSccSignal(UniversalBaseModel):
    clicks_bad: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksBad"), pydantic.Field(alias="clicksBad")
    ] = None
    clicks_image: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksImage"), pydantic.Field(alias="clicksImage")
    ] = None
    clicks_total: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="clicksTotal"), pydantic.Field(alias="clicksTotal")
    ] = None
    debug_info: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="debugInfo"),
        pydantic.Field(alias="debugInfo", description="For debugging purpose only."),
    ] = None
    """
    For debugging purpose only.
    """

    num_image_urls: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="numImageUrls"),
        pydantic.Field(
            alias="numImageUrls",
            description="This represents the number of urls with image clicks. A url can have both image and non-image clicks, in which case we set num_image_urls to be the ratio of image_clicks vs total clicks. For example, if a url has 10 total clicks and 7 image clicks, num_image_urls will be set to 0.7.",
        ),
    ] = None
    """
    This represents the number of urls with image clicks. A url can have both image and non-image clicks, in which case we set num_image_urls to be the ratio of image_clicks vs total clicks. For example, if a url has 10 total clicks and 7 image clicks, num_image_urls will be set to 0.7.
    """

    num_urls: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="numUrls"), pydantic.Field(alias="numUrls")
    ] = None
    pattern: typing.Optional[str] = pydantic.Field(default=None)
    """
    For debugging purpose only.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
