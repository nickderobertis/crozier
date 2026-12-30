

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_painted_element_logical_color_proto_color import GeostorePaintedElementLogicalColorProtoColor


class GeostorePaintedElementLogicalColorProto(UniversalBaseModel):
    """
    Painted element logical color. Most legal definitions only specify a color category (like "yellow") and don't specify an exact hue, rather stating that the colors must be distinguishable from each other. We refer to this as the "logical" color.
    """

    color: typing.Optional[GeostorePaintedElementLogicalColorProtoColor] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
