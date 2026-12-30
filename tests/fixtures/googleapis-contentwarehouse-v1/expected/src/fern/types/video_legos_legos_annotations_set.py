

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .youtube_discovery_legos_legos_annotations import YoutubeDiscoveryLegosLegosAnnotations


class VideoLegosLegosAnnotationsSet(UniversalBaseModel):
    feature_set_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="featureSetName"), pydantic.Field(alias="featureSetName")
    ] = None
    legos_annotations: typing_extensions.Annotated[
        typing.Optional[YoutubeDiscoveryLegosLegosAnnotations],
        FieldMetadata(alias="legosAnnotations"),
        pydantic.Field(alias="legosAnnotations"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
