

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mount_point_map_role_type import MountPointMapRoleType


class MountPointMap(UniversalBaseModel):
    """
    The share mount point.
    """

    mount_point: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="mountPoint"),
        pydantic.Field(alias="mountPoint", description="Mount point for the share."),
    ] = None
    """
    Mount point for the share.
    """

    role_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="roleId"),
        pydantic.Field(alias="roleId", description="ID of the role to which share is mounted."),
    ] = None
    """
    ID of the role to which share is mounted.
    """

    role_type: typing_extensions.Annotated[
        typing.Optional[MountPointMapRoleType],
        FieldMetadata(alias="roleType"),
        pydantic.Field(alias="roleType", description="Role type."),
    ] = None
    """
    Role type.
    """

    share_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="shareId"),
        pydantic.Field(alias="shareId", description="ID of the share mounted to the role VM."),
    ]
    """
    ID of the share mounted to the role VM.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
