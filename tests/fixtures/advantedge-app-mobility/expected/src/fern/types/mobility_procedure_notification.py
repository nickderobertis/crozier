

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .associate_id import AssociateId
from .link import Link
from .mobility_procedure_notification_target_app_info import MobilityProcedureNotificationTargetAppInfo
from .mobility_status import MobilityStatus
from .time_stamp import TimeStamp


class MobilityProcedureNotification(UniversalBaseModel):
    notification_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="notificationType"),
        pydantic.Field(alias="notificationType", description='Shall be set to "MobilityProcedureNotification".'),
    ]
    """
    Shall be set to "MobilityProcedureNotification".
    """

    time_stamp: typing_extensions.Annotated[
        typing.Optional[TimeStamp],
        FieldMetadata(alias="timeStamp"),
        pydantic.Field(alias="timeStamp", description="Date and time of the generation of the notification"),
    ] = None
    """
    Date and time of the generation of the notification
    """

    associate_id: typing_extensions.Annotated[
        typing.List[AssociateId],
        FieldMetadata(alias="associateId"),
        pydantic.Field(alias="associateId", description="1 to N identifiers to associate the information for specific"),
    ]
    """
    1 to N identifiers to associate the information for specific
    """

    mobility_status: typing_extensions.Annotated[
        MobilityStatus,
        FieldMetadata(alias="mobilityStatus"),
        pydantic.Field(
            alias="mobilityStatus",
            description="Indicate the status of the UE mobility. Values are defined as following 1 = INTERHOST_MOVEOUT_TRIGGERED. 2 = INTERHOST_MOVEOUT_COMPLETED. 3 = INTERHOST_MOVEOUT_FAILED. Other values are reserved.",
        ),
    ]
    """
    Indicate the status of the UE mobility. Values are defined as following 1 = INTERHOST_MOVEOUT_TRIGGERED. 2 = INTERHOST_MOVEOUT_COMPLETED. 3 = INTERHOST_MOVEOUT_FAILED. Other values are reserved.
    """

    target_app_info: typing_extensions.Annotated[
        typing.Optional[MobilityProcedureNotificationTargetAppInfo],
        FieldMetadata(alias="targetAppInfo"),
        pydantic.Field(alias="targetAppInfo"),
    ] = None
    links: typing_extensions.Annotated[Link, FieldMetadata(alias="_links"), pydantic.Field(alias="_links")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
