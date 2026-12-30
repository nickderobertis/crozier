

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .registration_info_device_information import RegistrationInfoDeviceInformation
from .registration_info_service_consumer_id import RegistrationInfoServiceConsumerId


class RegistrationInfo(UniversalBaseModel):
    app_mobility_service_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appMobilityServiceId"),
        pydantic.Field(
            alias="appMobilityServiceId",
            description="The identifier of registered application mobility service. Shall be absent in POST requests, and present otherwise.",
        ),
    ] = None
    """
    The identifier of registered application mobility service. Shall be absent in POST requests, and present otherwise.
    """

    device_information: typing_extensions.Annotated[
        typing.Optional[typing.List[RegistrationInfoDeviceInformation]],
        FieldMetadata(alias="deviceInformation"),
        pydantic.Field(
            alias="deviceInformation",
            description="If present, it specifies the device served by the application instance which is registering is registering the Application Mobility Service.",
        ),
    ] = None
    """
    If present, it specifies the device served by the application instance which is registering is registering the Application Mobility Service.
    """

    expiry_time: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="expiryTime"),
        pydantic.Field(
            alias="expiryTime",
            description='If present, it indicates the time of Application Mobility Service expiration from the time of registration accepted.The value "0" means infinite time, i.e. no expiration.The unit of expiry time is one second.',
        ),
    ] = None
    """
    If present, it indicates the time of Application Mobility Service expiration from the time of registration accepted.The value "0" means infinite time, i.e. no expiration.The unit of expiry time is one second.
    """

    service_consumer_id: typing_extensions.Annotated[
        RegistrationInfoServiceConsumerId,
        FieldMetadata(alias="serviceConsumerId"),
        pydantic.Field(alias="serviceConsumerId"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
