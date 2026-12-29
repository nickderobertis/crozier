

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .g_suite_principal import GSuitePrincipal


class Principal(UniversalBaseModel):
    """
    Reference to a user, group, or domain.
    """

    group_resource_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="groupResourceName"),
        pydantic.Field(
            alias="groupResourceName",
            description="This principal is a group identified using an external identity. The name field must specify the group resource name with this format: identitysources/{source_id}/groups/{ID}",
        ),
    ] = None
    """
    This principal is a group identified using an external identity. The name field must specify the group resource name with this format: identitysources/{source_id}/groups/{ID}
    """

    gsuite_principal: typing_extensions.Annotated[
        typing.Optional[GSuitePrincipal],
        FieldMetadata(alias="gsuitePrincipal"),
        pydantic.Field(
            alias="gsuitePrincipal", description="This principal is a Google Workspace user, group or domain."
        ),
    ] = None
    """
    This principal is a Google Workspace user, group or domain.
    """

    user_resource_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userResourceName"),
        pydantic.Field(
            alias="userResourceName",
            description="This principal is a user identified using an external identity. The name field must specify the user resource name with this format: identitysources/{source_id}/users/{ID}",
        ),
    ] = None
    """
    This principal is a user identified using an external identity. The name field must specify the user resource name with this format: identitysources/{source_id}/users/{ID}
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
