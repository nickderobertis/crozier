

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cloud_status import CloudStatus
from .provider import Provider
from .regions import Regions


class CloudSummary(UniversalBaseModel):
    id: str
    name: str
    status: CloudStatus
    provider: Provider
    region: Regions
    virtual_network_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="virtualNetworkID"), pydantic.Field(alias="virtualNetworkID")
    ]
    virtual_network_cidr: typing_extensions.Annotated[
        str, FieldMetadata(alias="virtualNetworkCIDR"), pydantic.Field(alias="virtualNetworkCIDR")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
