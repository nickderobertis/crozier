

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeEventNotificationWebhook(UniversalBaseModel):
    """
    A Webhook Schema
    """

    url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="Url"),
        pydantic.Field(alias="Url", description="The TPP Callback URL being registered with the LFI"),
    ] = None
    """
    The TPP Callback URL being registered with the LFI
    """

    is_active: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="IsActive"),
        pydantic.Field(
            alias="IsActive",
            description="The TPP specifying whether the LFI should send (IsActive true) or not send (IsActive false) Webhook Notifications to the TPP's Webhook URL",
        ),
    ] = None
    """
    The TPP specifying whether the LFI should send (IsActive true) or not send (IsActive false) Webhook Notifications to the TPP's Webhook URL
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
