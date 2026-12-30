

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PhotosPanoramaMetadata(UniversalBaseModel):
    spherical_panorama: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="sphericalPanorama"), pydantic.Field(alias="sphericalPanorama")
    ] = None
    vr180panorama: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="vr180Panorama"),
        pydantic.Field(
            alias="vr180Panorama", description="True if the image is a VR180 image. See go/3d180 for details."
        ),
    ] = None
    """
    True if the image is a VR180 image. See go/3d180 for details.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
