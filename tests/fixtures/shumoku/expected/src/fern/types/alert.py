

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .alert_severity import AlertSeverity
from .alert_status import AlertStatus


class Alert(UniversalBaseModel):
    id: str
    severity: AlertSeverity
    title: str
    description: typing.Optional[str] = None
    host: typing.Optional[str] = None
    host_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="hostId"), pydantic.Field(alias="hostId")
    ] = None
    node_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nodeId"), pydantic.Field(alias="nodeId")
    ] = None
    start_time: typing_extensions.Annotated[float, FieldMetadata(alias="startTime"), pydantic.Field(alias="startTime")]
    end_time: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="endTime"), pydantic.Field(alias="endTime")
    ] = None
    status: AlertStatus
    source: str
    received_at: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="receivedAt"), pydantic.Field(alias="receivedAt")
    ] = None
    url: typing.Optional[str] = None
    labels: typing.Optional[typing.Dict[str, str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
