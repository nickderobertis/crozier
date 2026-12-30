

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2system_host_info_response_load import GetApiV2SystemHostInfoResponseLoad
from .get_api_v2system_host_info_response_mem import GetApiV2SystemHostInfoResponseMem


class GetApiV2SystemHostInfoResponse(UniversalBaseModel):
    hostname: typing.Optional[str] = None
    arch: typing.Optional[str] = None
    mem: typing.Optional[GetApiV2SystemHostInfoResponseMem] = None
    uptime: typing.Optional[float] = pydantic.Field(default=None)
    """
    Host uptime in seconds
    """

    load: typing.Optional[GetApiV2SystemHostInfoResponseLoad] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
