

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LensDiscoveryStyleBoundingBox(UniversalBaseModel):
    """
    Bounding box with absolute integer coordinates.
    """

    x1: typing.Optional[int] = None
    x2: typing.Optional[int] = None
    y1: typing.Optional[int] = None
    y2: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
