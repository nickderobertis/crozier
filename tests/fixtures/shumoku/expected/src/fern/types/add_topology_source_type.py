

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .add_topology_source_type_purpose import AddTopologySourceTypePurpose
from .add_topology_source_type_type import AddTopologySourceTypeType


class AddTopologySourceType(UniversalBaseModel):
    type: AddTopologySourceTypeType
    purpose: typing.Optional[AddTopologySourceTypePurpose] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
