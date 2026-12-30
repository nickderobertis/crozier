

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_calypso_apps_universal_image import QualityCalypsoAppsUniversalImage


class QualityCalypsoAppsUniversalImageData(UniversalBaseModel):
    enhanced_image: typing_extensions.Annotated[
        typing.Optional[QualityCalypsoAppsUniversalImage],
        FieldMetadata(alias="enhancedImage"),
        pydantic.Field(
            alias="enhancedImage", description="iOS cover image, which includes the uni image from UAM only."
        ),
    ] = None
    """
    iOS cover image, which includes the uni image from UAM only.
    """

    feature_graphic: typing_extensions.Annotated[
        typing.Optional[QualityCalypsoAppsUniversalImage],
        FieldMetadata(alias="featureGraphic"),
        pydantic.Field(alias="featureGraphic", description="aka. promotional image / cover image."),
    ] = None
    """
    aka. promotional image / cover image.
    """

    screenshot: typing.Optional[typing.List[QualityCalypsoAppsUniversalImage]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
