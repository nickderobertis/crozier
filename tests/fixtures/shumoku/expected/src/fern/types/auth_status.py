

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .auth_status_auth_method import AuthStatusAuthMethod
from .auth_status_permissions_item import AuthStatusPermissionsItem
from .auth_status_role import AuthStatusRole


class AuthStatus(UniversalBaseModel):
    setup_complete: typing_extensions.Annotated[
        bool, FieldMetadata(alias="setupComplete"), pydantic.Field(alias="setupComplete")
    ]
    authenticated: bool
    subject: str
    role: AuthStatusRole
    auth_method: typing_extensions.Annotated[
        AuthStatusAuthMethod, FieldMetadata(alias="authMethod"), pydantic.Field(alias="authMethod")
    ]
    permissions: typing.List[AuthStatusPermissionsItem]
    public_demo: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="publicDemo"),
        pydantic.Field(
            alias="publicDemo",
            description="Compatibility field. Always false; public demos are isolated deployments, not an authentication mode.",
        ),
    ]
    """
    Compatibility field. Always false; public demos are isolated deployments, not an authentication mode.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
