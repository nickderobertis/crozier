

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .asset_uid import AssetUid
from .base64data import Base64Data
from .checker_status import CheckerStatus
from .credential_sharing import CredentialSharing
from .organization_uid import OrganizationUid
from .uid import Uid
from .updatable import Updatable
from .user_role_uid import UserRoleUid
from .user_uid import UserUid


class UserRoleCredential(Updatable):
    """
    Credential used by an application in context of a user role.
    """

    uid: typing.Optional[Uid] = None
    user_role_uid: typing_extensions.Annotated[
        typing.Optional[UserRoleUid], FieldMetadata(alias="userRoleUid"), pydantic.Field(alias="userRoleUid")
    ] = None
    asset_uid: typing_extensions.Annotated[
        typing.Optional[AssetUid], FieldMetadata(alias="assetUid"), pydantic.Field(alias="assetUid")
    ] = None
    organization_uid: typing_extensions.Annotated[
        typing.Optional[OrganizationUid],
        FieldMetadata(alias="organizationUid"),
        pydantic.Field(alias="organizationUid"),
    ] = None
    credential_data: typing_extensions.Annotated[
        Base64Data, FieldMetadata(alias="credentialData"), pydantic.Field(alias="credentialData")
    ]
    status: CheckerStatus
    last_checked_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastCheckedAt"),
        pydantic.Field(alias="lastCheckedAt", description="The last date time the credential was checked."),
    ] = None
    """
    The last date time the credential was checked.
    """

    sharing: CredentialSharing
    assigned_users: typing_extensions.Annotated[
        typing.Optional[typing.List[UserUid]],
        FieldMetadata(alias="assignedUsers"),
        pydantic.Field(alias="assignedUsers", description="User assigned to a credential and role."),
    ] = None
    """
    User assigned to a credential and role.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
