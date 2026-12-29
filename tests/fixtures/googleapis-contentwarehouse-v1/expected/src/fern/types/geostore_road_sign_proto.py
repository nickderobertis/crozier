

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_road_sign_component_proto import GeostoreRoadSignComponentProto


class GeostoreRoadSignProto(UniversalBaseModel):
    """
    A RoadSignProto holds the details of a road sign. Currently this is simply a list of the items that appear on the sign and their relative position.
    """

    component: typing.Optional[typing.List[GeostoreRoadSignComponentProto]] = pydantic.Field(default=None)
    """
    The list of components for a single road sign. A sign may be composed of multiple components, each with its own position and content.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
