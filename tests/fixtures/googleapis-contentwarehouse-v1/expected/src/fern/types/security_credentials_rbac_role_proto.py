

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsRbacRoleProto(UniversalBaseModel):
    """
    Principal associated with a given RBAC role. This principal is used by Sphinx Provisioning Service for RBAC provisionable (go/sphinx-rbacz).
    """

    name: typing.Optional[str] = None
    object_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="objectId"), pydantic.Field(alias="objectId")
    ] = None
    rbac_namespace: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rbacNamespace"),
        pydantic.Field(alias="rbacNamespace", description="DEPRECATED as of 01.11.2019"),
    ] = None
    """
    DEPRECATED as of 01.11.2019
    """

    rbac_role_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="rbacRoleName"),
        pydantic.Field(
            alias="rbacRoleName",
            description='Format: "role/z?" - "role" is the Sphinx globally unique name of the Sphinx role that provisions the RBAC role. - "/z?" suffix indicates which Zanzibar environment stores the role membership data ("/zd": dev, "/zs": staging, "/zp": prod, "/zt": local test instance). Example: "mysystem_myrole/zp"',
        ),
    ] = None
    """
    Format: "role/z?" - "role" is the Sphinx globally unique name of the Sphinx role that provisions the RBAC role. - "/z?" suffix indicates which Zanzibar environment stores the role membership data ("/zd": dev, "/zs": staging, "/zp": prod, "/zt": local test instance). Example: "mysystem_myrole/zp"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
