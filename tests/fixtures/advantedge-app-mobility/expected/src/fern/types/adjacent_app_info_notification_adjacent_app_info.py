

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .communication_interface import CommunicationInterface


class AdjacentAppInfoNotificationAdjacentAppInfo(UniversalBaseModel):
    app_instance_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="appInstanceId"),
        pydantic.Field(alias="appInstanceId", description="Identifier of the adjacent application instance."),
    ]
    """
    Identifier of the adjacent application instance.
    """

    comm_interface: typing_extensions.Annotated[
        typing.List[CommunicationInterface],
        FieldMetadata(alias="commInterface"),
        pydantic.Field(
            alias="commInterface",
            description="If present, it represents the communication interface(s) information of the application instance.",
        ),
    ]
    """
    If present, it represents the communication interface(s) information of the application instance.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
