

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .base64data import Base64Data
from .checker_status import CheckerStatus
from .credential_sharing import CredentialSharing


class UserRoleCredentialUpdate(UniversalBaseModel):
    """
    Update to a credential used by an application in context of a user role.
    """

    credential_data: typing_extensions.Annotated[
        typing.Optional[Base64Data], FieldMetadata(alias="credentialData"), pydantic.Field(alias="credentialData")
    ] = None
    status: typing.Optional[CheckerStatus] = None
    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastCheckedAt"),
        pydantic.Field(alias="lastCheckedAt", description="The last date time the credential was checked."),
    ] = None
    """
    The last date time the credential was checked.
    """

    sharing: typing.Optional[CredentialSharing] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
