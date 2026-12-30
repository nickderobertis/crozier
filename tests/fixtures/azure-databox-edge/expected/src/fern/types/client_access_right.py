

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .client_access_right_access_permission import ClientAccessRightAccessPermission


class ClientAccessRight(UniversalBaseModel):
    """
    The mapping between a particular client IP and the type of access client has on the NFS share.
    """

    access_permission: typing_extensions.Annotated[
        ClientAccessRightAccessPermission,
        FieldMetadata(alias="accessPermission"),
        pydantic.Field(alias="accessPermission", description="Type of access to be allowed for the client."),
    ]
    """
    Type of access to be allowed for the client.
    """

    client: str = pydantic.Field()
    """
    IP of the client.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
