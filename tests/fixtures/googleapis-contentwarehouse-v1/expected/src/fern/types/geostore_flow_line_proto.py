

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_curvature_proto import GeostoreCurvatureProto
from .geostore_track_proto import GeostoreTrackProto


class GeostoreFlowLineProto(UniversalBaseModel):
    """
    Wrapper to hold data related to a lane’s track, extendable for future data.
    """

    curvature: typing.Optional[GeostoreCurvatureProto] = pydantic.Field(default=None)
    """
    RESERVED
    """

    track: typing.Optional[GeostoreTrackProto] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
