

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .geostore_barrier_logical_material_proto_material_item import GeostoreBarrierLogicalMaterialProtoMaterialItem


class GeostoreBarrierLogicalMaterialProto(UniversalBaseModel):
    material: typing.Optional[typing.List[GeostoreBarrierLogicalMaterialProtoMaterialItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
