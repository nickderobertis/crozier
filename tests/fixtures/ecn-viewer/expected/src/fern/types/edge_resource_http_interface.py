

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .edge_resource_http_interface_endpoints_item import EdgeResourceHttpInterfaceEndpointsItem


class EdgeResourceHttpInterface(UniversalBaseModel):
    endpoints: typing.Optional[typing.List[EdgeResourceHttpInterfaceEndpointsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
