

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_visual_features_starbust_version import VideoContentSearchVisualFeaturesStarbustVersion


class VideoContentSearchVisualFeatures(UniversalBaseModel):
    """
    Startburst visual tokens or features, more details in go/starburst-mum-user-guide
    """

    features: typing.Optional[typing.List[float]] = pydantic.Field(default=None)
    """
    Starburst features semantic or visual/
    """

    starbust_version: typing_extensions.Annotated[
        typing.Optional[VideoContentSearchVisualFeaturesStarbustVersion],
        FieldMetadata(alias="starbustVersion"),
        pydantic.Field(alias="starbustVersion"),
    ] = None
    tokens: typing.Optional[typing.List[int]] = pydantic.Field(default=None)
    """
    Starburst visual tokens
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
