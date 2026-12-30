

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_pose_proto import GeostorePoseProto


class GeostoreTrackProto(UniversalBaseModel):
    index: typing.Optional[int] = pydantic.Field(default=None)
    """
    The index of this TrackProto in a list of TrackProtos.
    """

    pose: typing.Optional[typing.List[GeostorePoseProto]] = pydantic.Field(default=None)
    """
    The instantaneous pose of points along this track. The fields set inside each pose must be set consistently along the track.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
