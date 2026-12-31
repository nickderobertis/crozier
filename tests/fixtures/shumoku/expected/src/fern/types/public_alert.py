

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .public_alert_severity import PublicAlertSeverity
from .public_alert_status import PublicAlertStatus


class PublicAlert(UniversalBaseModel):
    id: str
    severity: PublicAlertSeverity
    status: PublicAlertStatus
    title: str
    host: typing.Optional[str] = None
    node_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nodeId"), pydantic.Field(alias="nodeId")
    ] = None
    start_time: typing_extensions.Annotated[float, FieldMetadata(alias="startTime"), pydantic.Field(alias="startTime")]
    end_time: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="endTime"), pydantic.Field(alias="endTime")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
