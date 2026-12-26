

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PreviewAssetsModel(UniversalBaseModel):
    """
    Grouped preview asset ids for an item, separated by media type.
    """

    image_preview_assets: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="imagePreviewAssets"),
        pydantic.Field(alias="imagePreviewAssets", description="Ordered list of image preview asset ids."),
    ] = None
    """
    Ordered list of image preview asset ids.
    """

    video_preview_assets: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="videoPreviewAssets"),
        pydantic.Field(alias="videoPreviewAssets", description="Ordered list of video preview asset ids."),
    ] = None
    """
    Ordered list of video preview asset ids.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
