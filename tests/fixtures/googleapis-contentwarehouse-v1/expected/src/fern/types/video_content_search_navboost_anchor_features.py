

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .video_content_search_navboost_anchor_features_source import VideoContentSearchNavboostAnchorFeaturesSource


class VideoContentSearchNavboostAnchorFeatures(UniversalBaseModel):
    """
    Features for queries generated using document navboost data with timed anchors.
    """

    anchor_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="anchorText"),
        pydantic.Field(alias="anchorText", description="The anchor text used in the generated query."),
    ] = None
    """
    The anchor text used in the generated query.
    """

    navboost_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="navboostText"),
        pydantic.Field(alias="navboostText", description="The navboost query used in the generated query."),
    ] = None
    """
    The navboost query used in the generated query.
    """

    source: typing.Optional[VideoContentSearchNavboostAnchorFeaturesSource] = pydantic.Field(default=None)
    """
    How the navboost-anchor query was constructed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
