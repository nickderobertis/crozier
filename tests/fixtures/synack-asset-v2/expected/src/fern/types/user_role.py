

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .authentication_strategies import AuthenticationStrategies
from .credential_counts import CredentialCounts
from .uid import Uid
from .updatable import Updatable
from .user_role_credential_summary import UserRoleCredentialSummary


class UserRole(Updatable):
    uid: typing.Optional[Uid] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    Unique name for the role with the mobile or web application.
    """

    scannable: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Only roles with this property set to true will be scanned by automated scanners.
    """

    authentication_strategies: typing_extensions.Annotated[
        typing.Optional[AuthenticationStrategies],
        FieldMetadata(alias="authenticationStrategies"),
        pydantic.Field(alias="authenticationStrategies"),
    ] = None
    credentials: typing.Optional[typing.List[UserRoleCredentialSummary]] = pydantic.Field(default=None)
    """
    Credentials owned by this role.
    """

    credential_counts: typing_extensions.Annotated[
        typing.Optional[CredentialCounts],
        FieldMetadata(alias="credentialCounts"),
        pydantic.Field(alias="credentialCounts"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
