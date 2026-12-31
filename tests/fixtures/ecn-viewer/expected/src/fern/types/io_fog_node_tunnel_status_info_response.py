

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class IoFogNodeTunnelStatusInfoResponse(UniversalBaseModel):
    username: typing.Optional[str] = None
    host: typing.Optional[str] = None
    remote_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="remotePort"), pydantic.Field(alias="remotePort")
    ] = None
    local_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="localPort"), pydantic.Field(alias="localPort")
    ] = None
    status: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
