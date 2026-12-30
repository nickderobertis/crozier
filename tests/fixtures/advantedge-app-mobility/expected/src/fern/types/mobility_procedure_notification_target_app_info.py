

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .communication_interface import CommunicationInterface


class MobilityProcedureNotificationTargetAppInfo(UniversalBaseModel):
    app_instance_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="appInstanceId"),
        pydantic.Field(alias="appInstanceId", description="Identifiers of the target application instance."),
    ]
    """
    Identifiers of the target application instance.
    """

    comm_interface: typing_extensions.Annotated[
        typing.Optional[CommunicationInterface],
        FieldMetadata(alias="commInterface"),
        pydantic.Field(
            alias="commInterface",
            description="If present, it specifies the communication interface of the application instance.",
        ),
    ] = None
    """
    If present, it specifies the communication interface of the application instance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
