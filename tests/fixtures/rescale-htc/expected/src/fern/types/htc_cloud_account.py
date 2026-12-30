

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .aws_account_permissions import AwsAccountPermissions
from .htc_cloud_account_network_configuration import HtcCloudAccountNetworkConfiguration
from .sce_configuration import SceConfiguration


class HtcCloudAccount(UniversalBaseModel):
    cloud_account_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="cloudAccountId"),
        pydantic.Field(alias="cloudAccountId", description="AWS Account Id or GCP project name"),
    ]
    """
    AWS Account Id or GCP project name
    """

    organization_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="organizationCode"), pydantic.Field(alias="organizationCode")
    ] = None
    csp: str
    network: typing.Optional[HtcCloudAccountNetworkConfiguration] = None
    sce: typing.Optional[SceConfiguration] = None
    workspace_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="workspaceIds"), pydantic.Field(alias="workspaceIds")
    ] = None
    rescale_roles: typing_extensions.Annotated[
        AwsAccountPermissions, FieldMetadata(alias="rescaleRoles"), pydantic.Field(alias="rescaleRoles")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
