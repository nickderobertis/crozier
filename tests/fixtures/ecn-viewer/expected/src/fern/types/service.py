

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class Service(UniversalBaseModel):
    name: typing.Optional[str] = None
    type: typing.Optional[str] = None
    resource: typing.Optional[str] = None
    default_bridge: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="defaultBridge"), pydantic.Field(alias="defaultBridge")
    ] = None
    bridge_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="bridgePort"), pydantic.Field(alias="bridgePort")
    ] = None
    target_port: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="targetPort"), pydantic.Field(alias="targetPort")
    ] = None
    tags: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
