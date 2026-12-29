

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.database_token_access_token import DatabaseTokenAccessToken
from ...types.database_token_created_at import DatabaseTokenCreatedAt
from ...types.database_token_description import DatabaseTokenDescription
from ...types.database_token_expires_at import DatabaseTokenExpiresAt
from ...types.database_token_permissions import DatabaseTokenPermissions
from ...types.database_token_revoked_at import DatabaseTokenRevokedAt
from ...types.uuid_v4 import UuidV4


class CreateDatabaseTokenResponse(UniversalBaseModel):
    id: UuidV4 = pydantic.Field()
    """
    The ID of the database token
    """

    description: DatabaseTokenDescription
    permissions: DatabaseTokenPermissions
    created_at: typing_extensions.Annotated[
        DatabaseTokenCreatedAt, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    access_token: typing_extensions.Annotated[
        DatabaseTokenAccessToken, FieldMetadata(alias="accessToken"), pydantic.Field(alias="accessToken")
    ]
    expires_at: typing_extensions.Annotated[
        typing.Optional[DatabaseTokenExpiresAt], FieldMetadata(alias="expiresAt"), pydantic.Field(alias="expiresAt")
    ] = None
    revoked_at: typing_extensions.Annotated[
        typing.Optional[DatabaseTokenRevokedAt], FieldMetadata(alias="revokedAt"), pydantic.Field(alias="revokedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
