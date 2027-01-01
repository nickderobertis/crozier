

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .dfsp_connectivity_status_item import DfspConnectivityStatusItem


class DfspsConnectivityStatusResponse(UniversalBaseModel):
    dfsps: typing.List[DfspConnectivityStatusItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
