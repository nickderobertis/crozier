

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_ski_trail_proto_difficulty import GeostoreSkiTrailProtoDifficulty
from .geostore_ski_trail_proto_type import GeostoreSkiTrailProtoType


class GeostoreSkiTrailProto(UniversalBaseModel):
    """
    This protocol buffer holds attributes for features of TYPE_SKI_TRAIL.
    """

    difficulty: typing.Optional[GeostoreSkiTrailProtoDifficulty] = None
    type: typing.Optional[GeostoreSkiTrailProtoType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
