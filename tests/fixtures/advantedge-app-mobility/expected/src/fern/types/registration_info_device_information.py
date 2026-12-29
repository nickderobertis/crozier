

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .app_mobility_service_level import AppMobilityServiceLevel
from .associate_id import AssociateId
from .context_transfer_state import ContextTransferState


class RegistrationInfoDeviceInformation(UniversalBaseModel):
    associate_id: typing_extensions.Annotated[
        AssociateId, FieldMetadata(alias="associateId"), pydantic.Field(alias="associateId")
    ]
    app_mobility_service_level: typing_extensions.Annotated[
        typing.Optional[AppMobilityServiceLevel],
        FieldMetadata(alias="appMobilityServiceLevel"),
        pydantic.Field(alias="appMobilityServiceLevel"),
    ] = None
    context_transfer_state: typing_extensions.Annotated[
        typing.Optional[ContextTransferState],
        FieldMetadata(alias="contextTransferState"),
        pydantic.Field(alias="contextTransferState"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
