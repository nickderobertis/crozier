

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RegistrationInfoServiceConsumerId(UniversalBaseModel):
    """
    The identifier of service consumer requesting the application mobility service, i.e. either the application instance ID or the MEC platform ID.
    """

    app_instance_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="appInstanceId"),
        pydantic.Field(
            alias="appInstanceId",
            description="If present, it represents the identifier of the application instance registering the Application Mobility Service.",
        ),
    ] = None
    """
    If present, it represents the identifier of the application instance registering the Application Mobility Service.
    """

    mep_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mepId"),
        pydantic.Field(
            alias="mepId",
            description="If present, it represents the identifier of the MEC platform registering the Application Mobility Service.",
        ),
    ] = None
    """
    If present, it represents the identifier of the MEC platform registering the Application Mobility Service.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
