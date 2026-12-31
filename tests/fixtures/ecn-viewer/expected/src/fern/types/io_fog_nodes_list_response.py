

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .io_fog_node_info_response import IoFogNodeInfoResponse


class IoFogNodesListResponse(UniversalBaseModel):
    fogs: typing.Optional[typing.List[IoFogNodeInfoResponse]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
