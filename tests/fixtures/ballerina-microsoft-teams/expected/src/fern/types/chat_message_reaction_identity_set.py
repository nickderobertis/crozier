

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .identity_set_application import IdentitySetApplication
from .identity_set_device import IdentitySetDevice
from .identity_set_user import IdentitySetUser


class ChatMessageReactionIdentitySet(UniversalBaseModel):
    odata_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="@odata.type"), pydantic.Field(alias="@odata.type")
    ] = None
    application: typing.Optional[IdentitySetApplication] = pydantic.Field(default=None)
    """
    Optional. The application associated with this action
    """

    device: typing.Optional[IdentitySetDevice] = pydantic.Field(default=None)
    """
    Optional. The device associated with this action
    """

    user: typing.Optional[IdentitySetUser] = pydantic.Field(default=None)
    """
    Optional. The user associated with this action
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
