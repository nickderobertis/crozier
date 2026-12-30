

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .container_details import ContainerDetails
from .instance_labels import InstanceLabels
from .instant import Instant
from .rescale_job_status import RescaleJobStatus


class RescaleJobStatusEvent(UniversalBaseModel):
    event_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="eventId"), pydantic.Field(alias="eventId")
    ] = None
    job_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="jobId"), pydantic.Field(alias="jobId")
    ] = None
    date_time: typing_extensions.Annotated[
        typing.Optional[Instant], FieldMetadata(alias="dateTime"), pydantic.Field(alias="dateTime")
    ] = None
    status_reason: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="statusReason"), pydantic.Field(alias="statusReason")
    ] = None
    container: typing.Optional[ContainerDetails] = None
    status: typing.Optional[RescaleJobStatus] = None
    instance_labels: typing_extensions.Annotated[
        typing.Optional[InstanceLabels], FieldMetadata(alias="instanceLabels"), pydantic.Field(alias="instanceLabels")
    ] = None
    instance_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="instanceId"), pydantic.Field(alias="instanceId")
    ] = None
    user_cancelled_event: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="userCancelledEvent"), pydantic.Field(alias="userCancelledEvent")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
