

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_physical_line_proto import GeostorePhysicalLineProto


class GeostoreLinearStripePatternProto(UniversalBaseModel):
    line: typing.Optional[typing.List[GeostorePhysicalLineProto]] = pydantic.Field(default=None)
    """
    A linear marker may consist of one or more parallel physical lines. These are ordered left to right along the direction of the marker core polyline.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
