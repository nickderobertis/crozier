

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GeostorePoseProto(UniversalBaseModel):
    """
    A pose is an object's position in space, as well as its orientation. All fields except lat and lng are optional. All fields are in the WGS-84 ellipsoid, and rotations are right-hand rule (i.e. if the right hand thumb points along a vector, curled fingers indicate positive rotation direction). An un-rotated pose would be pointing due North, along the surface of the ellipsoid. Rotations are applied in the order: yaw, pitch, roll. Note that the rotation axes are rotated along with the model for each rotation step. WARNING: This proto is not meant to be used directly. Please use the provided libraries: //geostore/base/public/pose.h //java/com/google/geostore/base/Pose.java
    """

    altitude: typing.Optional[float] = pydantic.Field(default=None)
    """
    The height of the pose. A positive height is above the WGS-84 ellipsoid in meters; negative is below.
    """

    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    The index of the PoseProto in a list of PoseProtos.
    """

    lat: typing.Optional[float] = pydantic.Field(default=None)
    """
    The latitude of the pose in degrees [-90, 90].
    """

    lng: typing.Optional[float] = pydantic.Field(default=None)
    """
    The longitude of the pose in degrees (-180,180].
    """

    pitch: typing.Optional[float] = pydantic.Field(default=None)
    """
    The rotation around the longitude line East tangent in degrees [-90, 90].
    """

    roll: typing.Optional[float] = pydantic.Field(default=None)
    """
    The rotation around the latitude line North tangent in degrees (-180, 180].
    """

    yaw: typing.Optional[float] = pydantic.Field(default=None)
    """
    The rotation around the Up vector, from North, in degrees (-180, 180].
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
