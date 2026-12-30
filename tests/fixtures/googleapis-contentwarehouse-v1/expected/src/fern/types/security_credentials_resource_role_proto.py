

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SecurityCredentialsResourceRoleProto(UniversalBaseModel):
    """
    A type of sharing target that points to some resource's ACL. Used to refer to the set of Principals that have the given privilege ('role_id') for the given resource ('application_id', 'object_id', 'object_part'). The meaning of 'role_id' is interpreted only by implementations of AclRpcService and is usually dependent on 'application_id' All fields except object_part are required. If present, object_part must be non-empty.
    """

    application_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="applicationId"), pydantic.Field(alias="applicationId")
    ] = None
    object_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="objectId"), pydantic.Field(alias="objectId")
    ] = None
    object_part: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="objectPart"), pydantic.Field(alias="objectPart")
    ] = None
    role_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="roleId"), pydantic.Field(alias="roleId")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
