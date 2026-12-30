

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityCalypsoAppsUniversalAuLiveOpFormat(UniversalBaseModel):
    """
    Contains the format information for a single LiveOp/LiveEvent. Next ID: 11
    """

    deeplink: typing.Optional[str] = None
    description: typing.Optional[str] = None
    eyebrow: typing.Optional[str] = pydantic.Field(default=None)
    """
    iOS only, kind of event type
    """

    image_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="imageUrl"), pydantic.Field(alias="imageUrl")
    ] = None
    original_image_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="originalImageUrl"), pydantic.Field(alias="originalImageUrl")
    ] = None
    square_image_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="squareImageUrl"), pydantic.Field(alias="squareImageUrl")
    ] = None
    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    iOS only, sort of start schedule
    """

    title: typing.Optional[str] = None
    video_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="videoId"), pydantic.Field(alias="videoId")
    ] = None
    video_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="videoUrl"), pydantic.Field(alias="videoUrl")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
