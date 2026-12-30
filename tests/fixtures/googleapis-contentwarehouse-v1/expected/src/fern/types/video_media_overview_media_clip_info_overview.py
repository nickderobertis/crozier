

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VideoMediaOverviewMediaClipInfoOverview(UniversalBaseModel):
    """
    Video clip info description with no PII.
    """

    has_geolocation: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasGeolocation"),
        pydantic.Field(alias="hasGeolocation", description="Corresponds to vsi.video_clip_info().has_geolocation()"),
    ] = None
    """
    Corresponds to vsi.video_clip_info().has_geolocation()
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
