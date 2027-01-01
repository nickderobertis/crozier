

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .tailnet_settings_users_role_allowed_to_join_external_tailnets import (
    TailnetSettingsUsersRoleAllowedToJoinExternalTailnets,
)


class TailnetSettings(UniversalBaseModel):
    """
    Settings for a tailnet.
    """

    acls_externally_managed_on: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="aclsExternallyManagedOn"),
        pydantic.Field(
            alias="aclsExternallyManagedOn",
            description="Prevents users from editing policies in the admin console to avoid conflicts with external management workflows like GitOps or Terraform.",
        ),
    ] = None
    """
    Prevents users from editing policies in the admin console to avoid conflicts with external management workflows like GitOps or Terraform.
    """

    acls_external_link: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="aclsExternalLink"),
        pydantic.Field(
            alias="aclsExternalLink",
            description="Link to the external tailnet policy definition or management solution for this tailnet.",
        ),
    ] = None
    """
    Link to the external tailnet policy definition or management solution for this tailnet.
    """

    devices_approval_on: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="devicesApprovalOn"),
        pydantic.Field(
            alias="devicesApprovalOn",
            description="Whether [device approval](/kb/1099/device-approval) is enabled for the tailnet.",
        ),
    ] = None
    """
    Whether [device approval](/kb/1099/device-approval) is enabled for the tailnet.
    """

    devices_auto_updates_on: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="devicesAutoUpdatesOn"),
        pydantic.Field(
            alias="devicesAutoUpdatesOn",
            description="Whether [auto updates](/kb/1067/update#auto-updates) are enabled for devices that belong to this tailnet.",
        ),
    ] = None
    """
    Whether [auto updates](/kb/1067/update#auto-updates) are enabled for devices that belong to this tailnet.
    """

    devices_key_duration_days: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="devicesKeyDurationDays"),
        pydantic.Field(
            alias="devicesKeyDurationDays",
            description="The [key expiry](/kb/1028/key-expiry) duration for devices on this tailnet.",
        ),
    ] = None
    """
    The [key expiry](/kb/1028/key-expiry) duration for devices on this tailnet.
    """

    users_approval_on: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="usersApprovalOn"),
        pydantic.Field(
            alias="usersApprovalOn",
            description="Whether [user approval](/kb/1239/user-approval) is enabled for this tailnet.",
        ),
    ] = None
    """
    Whether [user approval](/kb/1239/user-approval) is enabled for this tailnet.
    """

    users_role_allowed_to_join_external_tailnets: typing_extensions.Annotated[
        typing.Optional[TailnetSettingsUsersRoleAllowedToJoinExternalTailnets],
        FieldMetadata(alias="usersRoleAllowedToJoinExternalTailnets"),
        pydantic.Field(
            alias="usersRoleAllowedToJoinExternalTailnets",
            description="Which user roles are allowed to [join external tailnets](/kb/1271/invite-any-user).",
        ),
    ] = None
    """
    Which user roles are allowed to [join external tailnets](/kb/1271/invite-any-user).
    """

    network_flow_logging_on: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="networkFlowLoggingOn"),
        pydantic.Field(
            alias="networkFlowLoggingOn",
            description="Whether [network flog logs](/kb/1219/network-flow-logs) are enabled for the tailnet.",
        ),
    ] = None
    """
    Whether [network flog logs](/kb/1219/network-flow-logs) are enabled for the tailnet.
    """

    regional_routing_on: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="regionalRoutingOn"),
        pydantic.Field(
            alias="regionalRoutingOn",
            description="Whether [regional routing](/kb/1115/high-availability#regional-routing) is enabled for the tailnet.",
        ),
    ] = None
    """
    Whether [regional routing](/kb/1115/high-availability#regional-routing) is enabled for the tailnet.
    """

    posture_identity_collection_on: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="postureIdentityCollectionOn"),
        pydantic.Field(
            alias="postureIdentityCollectionOn",
            description="Whether [identity collection](/kb/1326/device-identity) is enabled for [device posture](/kb/1288/device-posture) integrations for the tailnet.",
        ),
    ] = None
    """
    Whether [identity collection](/kb/1326/device-identity) is enabled for [device posture](/kb/1288/device-posture) integrations for the tailnet.
    """

    https_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="httpsEnabled"),
        pydantic.Field(
            alias="httpsEnabled",
            description="Whether provisioning of [HTTPS certificates](/kb/1153/enabling-https) is enabled for this tailnet.",
        ),
    ] = None
    """
    Whether provisioning of [HTTPS certificates](/kb/1153/enabling-https) is enabled for this tailnet.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
