

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .boundary_ring import BoundaryRing
from .links import Links
from .route_line import RouteLine
from .sketch_line import SketchLine


class Trail(UniversalBaseModel):
    route: RouteLine
    boundary: typing.Optional[BoundaryRing] = None
    sketch: typing.Optional[SketchLine] = None
    links: typing.Optional[Links] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
