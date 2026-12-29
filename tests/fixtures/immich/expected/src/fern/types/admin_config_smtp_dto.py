

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .admin_config_smtp_transport_dto import AdminConfigSmtpTransportDto


class AdminConfigSmtpDto(UniversalBaseModel):
    enabled: bool = pydantic.Field()
    """
    Whether SMTP email notifications are enabled
    """

    from_: typing_extensions.Annotated[
        str, FieldMetadata(alias="from"), pydantic.Field(alias="from", description="Email address to send from")
    ]
    """
    Email address to send from
    """

    reply_to: typing_extensions.Annotated[
        str, FieldMetadata(alias="replyTo"), pydantic.Field(alias="replyTo", description="Email address for replies")
    ]
    """
    Email address for replies
    """

    transport: AdminConfigSmtpTransportDto

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
