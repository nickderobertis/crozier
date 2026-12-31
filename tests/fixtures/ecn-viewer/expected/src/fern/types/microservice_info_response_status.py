

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class MicroserviceInfoResponseStatus(UniversalBaseModel):
    status: typing.Optional[str] = None
    operating_duration: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="operatingDuration"), pydantic.Field(alias="operatingDuration")
    ] = None
    start_time: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="startTime"), pydantic.Field(alias="startTime")
    ] = None
    cpu_usage: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="cpuUsage"), pydantic.Field(alias="cpuUsage")
    ] = None
    memory_usage: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="memoryUsage"), pydantic.Field(alias="memoryUsage")
    ] = None
    container_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="containerId"), pydantic.Field(alias="containerId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
