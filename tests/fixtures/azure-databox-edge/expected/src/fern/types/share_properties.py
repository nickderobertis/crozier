

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .azure_container_info import AzureContainerInfo
from .client_access_right import ClientAccessRight
from .mount_point_map import MountPointMap
from .refresh_details import RefreshDetails
from .share_properties_access_protocol import SharePropertiesAccessProtocol
from .share_properties_data_policy import SharePropertiesDataPolicy
from .share_properties_monitoring_status import SharePropertiesMonitoringStatus
from .share_properties_share_status import SharePropertiesShareStatus
from .user_access_right import UserAccessRight


class ShareProperties(UniversalBaseModel):
    """
    The share properties.
    """

    access_protocol: typing_extensions.Annotated[
        SharePropertiesAccessProtocol,
        FieldMetadata(alias="accessProtocol"),
        pydantic.Field(alias="accessProtocol", description="Access protocol to be used by the share."),
    ]
    """
    Access protocol to be used by the share.
    """

    azure_container_info: typing_extensions.Annotated[
        typing.Optional[AzureContainerInfo],
        FieldMetadata(alias="azureContainerInfo"),
        pydantic.Field(alias="azureContainerInfo"),
    ] = None
    client_access_rights: typing_extensions.Annotated[
        typing.Optional[typing.List[ClientAccessRight]],
        FieldMetadata(alias="clientAccessRights"),
        pydantic.Field(
            alias="clientAccessRights",
            description="List of IP addresses and corresponding access rights on the share(required for NFS protocol).",
        ),
    ] = None
    """
    List of IP addresses and corresponding access rights on the share(required for NFS protocol).
    """

    data_policy: typing_extensions.Annotated[
        typing.Optional[SharePropertiesDataPolicy],
        FieldMetadata(alias="dataPolicy"),
        pydantic.Field(alias="dataPolicy", description="Data policy of the share."),
    ] = None
    """
    Data policy of the share.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    Description for the share.
    """

    monitoring_status: typing_extensions.Annotated[
        SharePropertiesMonitoringStatus,
        FieldMetadata(alias="monitoringStatus"),
        pydantic.Field(alias="monitoringStatus", description="Current monitoring status of the share."),
    ]
    """
    Current monitoring status of the share.
    """

    refresh_details: typing_extensions.Annotated[
        typing.Optional[RefreshDetails], FieldMetadata(alias="refreshDetails"), pydantic.Field(alias="refreshDetails")
    ] = None
    share_mappings: typing_extensions.Annotated[
        typing.Optional[typing.List[MountPointMap]],
        FieldMetadata(alias="shareMappings"),
        pydantic.Field(alias="shareMappings", description="Share mount point to the role."),
    ] = None
    """
    Share mount point to the role.
    """

    share_status: typing_extensions.Annotated[
        SharePropertiesShareStatus,
        FieldMetadata(alias="shareStatus"),
        pydantic.Field(alias="shareStatus", description="Current status of the share."),
    ]
    """
    Current status of the share.
    """

    user_access_rights: typing_extensions.Annotated[
        typing.Optional[typing.List[UserAccessRight]],
        FieldMetadata(alias="userAccessRights"),
        pydantic.Field(
            alias="userAccessRights",
            description="Mapping of users and corresponding access rights on the share (required for SMB protocol).",
        ),
    ] = None
    """
    Mapping of users and corresponding access rights on the share (required for SMB protocol).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
