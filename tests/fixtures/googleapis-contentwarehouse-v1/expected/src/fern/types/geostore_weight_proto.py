

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_weight_proto_unit import GeostoreWeightProtoUnit


class GeostoreWeightProto(UniversalBaseModel):
    """
    A weight with a numerical value and unit.
    """

    unit: typing.Optional[GeostoreWeightProtoUnit] = None
    weight: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
