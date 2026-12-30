

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .communication_interface import CommunicationInterface
from .mec_host_information import MecHostInformation


class AdjacentAppInstanceInfo(UniversalBaseModel):
    app_d_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="appDId"),
        pydantic.Field(alias="appDId", description="Identifier of the application descriptor."),
    ]
    """
    Identifier of the application descriptor.
    """

    app_instance_comm_link: typing_extensions.Annotated[
        typing.List[CommunicationInterface],
        FieldMetadata(alias="appInstanceCommLink"),
        pydantic.Field(
            alias="appInstanceCommLink", description="It specifies the communication interface of application instance."
        ),
    ]
    """
    It specifies the communication interface of application instance.
    """

    app_instance_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="appInstanceId"),
        pydantic.Field(alias="appInstanceId", description="Identifier of the application instance."),
    ]
    """
    Identifier of the application instance.
    """

    mec_host_information: typing_extensions.Annotated[
        typing.Optional[MecHostInformation],
        FieldMetadata(alias="mecHostInformation"),
        pydantic.Field(alias="mecHostInformation"),
    ] = None
    registered_instance_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="registeredInstanceId"),
        pydantic.Field(
            alias="registeredInstanceId",
            description='dentifier of the application instance that registers to the AMS, which is instantiated from the application descriptor identified by the attribute "appDId".',
        ),
    ] = None
    """
    dentifier of the application instance that registers to the AMS, which is instantiated from the application descriptor identified by the attribute "appDId".
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
