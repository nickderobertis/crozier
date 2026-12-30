

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_dimension_proto_unit import GeostoreDimensionProtoUnit


class GeostoreDimensionProto(UniversalBaseModel):
    """
    A dimension with a numerical value and unit. This can be a height, width, or length.
    """

    dimension: typing.Optional[float] = None
    unit: typing.Optional[GeostoreDimensionProtoUnit] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
