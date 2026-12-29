

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .assistant_verticals_homeautomation_proto_action_project_config import (
    AssistantVerticalsHomeautomationProtoActionProjectConfig,
)
from .assistant_verticals_homeautomation_proto_agent_device_id import AssistantVerticalsHomeautomationProtoAgentDeviceId
from .assistant_verticals_homeautomation_proto_agent_information import (
    AssistantVerticalsHomeautomationProtoAgentInformation,
)
from .assistant_verticals_homeautomation_proto_attributes import AssistantVerticalsHomeautomationProtoAttributes
from .assistant_verticals_homeautomation_proto_home_automation_meta_data_other_device_sources_item import (
    AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataOtherDeviceSourcesItem,
)
from .assistant_verticals_homeautomation_proto_home_automation_meta_data_parent_type_item import (
    AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem,
)
from .assistant_verticals_homeautomation_proto_home_automation_meta_data_report_state_status import (
    AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataReportStateStatus,
)
from .assistant_verticals_homeautomation_proto_home_automation_meta_data_supported_traits import (
    AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataSupportedTraits,
)
from .assistant_verticals_homeautomation_proto_home_automation_meta_data_voice_match_required import (
    AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataVoiceMatchRequired,
)
from .assistant_verticals_homeautomation_proto_matter_unique_id import (
    AssistantVerticalsHomeautomationProtoMatterUniqueId,
)
from .assistant_verticals_homeautomation_proto_physical_location import (
    AssistantVerticalsHomeautomationProtoPhysicalLocation,
)
from .assistant_verticals_homeautomation_proto_role_information import (
    AssistantVerticalsHomeautomationProtoRoleInformation,
)
from .assistant_verticals_homeautomation_proto_smart_device_management_data import (
    AssistantVerticalsHomeautomationProtoSmartDeviceManagementData,
)
from .assistant_verticals_homeautomation_proto_smart_home_features import (
    AssistantVerticalsHomeautomationProtoSmartHomeFeatures,
)
from .assistant_verticals_homeautomation_proto_supported_structure_features import (
    AssistantVerticalsHomeautomationProtoSupportedStructureFeatures,
)
from .home_graph_common_routing_table import HomeGraphCommonRoutingTable
from .home_graph_common_trait_routing_hints import HomeGraphCommonTraitRoutingHints


class AssistantVerticalsHomeautomationProtoHomeAutomationMetaData(UniversalBaseModel):
    """
    Next ID: 45
    """

    action_project_configs: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantVerticalsHomeautomationProtoActionProjectConfig]],
        FieldMetadata(alias="actionProjectConfigs"),
        pydantic.Field(alias="actionProjectConfigs", description="Custom actions that this item supports."),
    ] = None
    """
    Custom actions that this item supports.
    """

    agent_information: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoAgentInformation],
        FieldMetadata(alias="agentInformation"),
        pydantic.Field(alias="agentInformation", description="Agent details."),
    ] = None
    """
    Agent details.
    """

    assistant_device_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="assistantDeviceId"),
        pydantic.Field(
            alias="assistantDeviceId",
            description="Device ID that matches the ID passed from the device to discourse_context when a user issues a query to an Assistant-enabled device that is registered with Cast (via CCS (see go/castservers)), or some other service.",
        ),
    ] = None
    """
    Device ID that matches the ID passed from the device to discourse_context when a user issues a query to an Assistant-enabled device that is registered with Cast (via CCS (see go/castservers)), or some other service.
    """

    attributes: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Attributes data as provided from SYNC. This gets used in mutation and execution and in some potential cases, in biasing.
    """

    creator_gaia_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="creatorGaiaId"),
        pydantic.Field(
            alias="creatorGaiaId",
            description="See Device.creator_gaia_ids in //home/graph/proto/service/types.proto. If empty, the GAIA ID from the request EUC is assumed to be the creator. We only need at most one creator_gaia_id.",
        ),
    ] = None
    """
    See Device.creator_gaia_ids in //home/graph/proto/service/types.proto. If empty, the GAIA ID from the request EUC is assumed to be the creator. We only need at most one creator_gaia_id.
    """

    derived_type: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="derivedType"),
        pydantic.Field(
            alias="derivedType",
            description='Any types that are not the given item type, but derived later. For example, if an item has type action.devices.types.OUTLET but is named "floor lamp" we can derive that it also has type action.devices.types.LIGHT. Also considered along with |type| when triggering type-based actions.',
        ),
    ] = None
    """
    Any types that are not the given item type, but derived later. For example, if an item has type action.devices.types.OUTLET but is named "floor lamp" we can derive that it also has type action.devices.types.LIGHT. Also considered along with |type| when triggering type-based actions.
    """

    device_model_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="deviceModelId"),
        pydantic.Field(
            alias="deviceModelId",
            description="See note in home_graph.proto; loaded into DE now to avoid having to double-read assistant settings records as per go/smarthome-removing-assistant-settings",
        ),
    ] = None
    """
    See note in home_graph.proto; loaded into DE now to avoid having to double-read assistant settings records as per go/smarthome-removing-assistant-settings
    """

    gcm_execution_address: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="gcmExecutionAddress"),
        pydantic.Field(
            alias="gcmExecutionAddress",
            description="GCM address for cloud execution across google cloud messaging rather than 3p cloud.",
        ),
    ] = None
    """
    GCM address for cloud execution across google cloud messaging rather than 3p cloud.
    """

    group_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="groupIds"),
        pydantic.Field(
            alias="groupIds",
            description="List of parent group IDs, if the device is added to one or multiple device groups (see go/home-groups). Will be consumed by Smart Home APIs and (in the future) Assistant CTF to populate the group member list of device groups.",
        ),
    ] = None
    """
    List of parent group IDs, if the device is added to one or multiple device groups (see go/home-groups). Will be consumed by Smart Home APIs and (in the future) Assistant CTF to populate the group member list of device groups.
    """

    hash_value: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="hashValue"),
        pydantic.Field(alias="hashValue", description="The hash value from go/de-consistency-check"),
    ] = None
    """
    The hash value from go/de-consistency-check
    """

    lanscan_opted_in: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lanscanOptedIn"),
        pydantic.Field(
            alias="lanscanOptedIn",
            description="Whether local home platform should discover new devices via LAN for the structure.",
        ),
    ] = None
    """
    Whether local home platform should discover new devices via LAN for the structure.
    """

    matter_unique_id: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoMatterUniqueId],
        FieldMetadata(alias="matterUniqueId"),
        pydantic.Field(alias="matterUniqueId", description="Matter Unique ID. Contains VID/PID information"),
    ] = None
    """
    Matter Unique ID. Contains VID/PID information
    """

    model_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modelName"),
        pydantic.Field(
            alias="modelName",
            description="Model name from HomeGraph, populated from model_manifest.model_name. See b/200087451.",
        ),
    ] = None
    """
    Model name from HomeGraph, populated from model_manifest.model_name. See b/200087451.
    """

    notification_enabled_by_user: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="notificationEnabledByUser"),
        pydantic.Field(
            alias="notificationEnabledByUser",
            description="Indicates whether notifications have been enabled by a user and will be announced for this device. This is set by the user within the Google app settings, and Google will announce the device notification only if both notification_supported_by_agent and notification_enabled_by_user are true.",
        ),
    ] = None
    """
    Indicates whether notifications have been enabled by a user and will be announced for this device. This is set by the user within the Google app settings, and Google will announce the device notification only if both notification_supported_by_agent and notification_enabled_by_user are true.
    """

    notification_supported_by_agent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="notificationSupportedByAgent"),
        pydantic.Field(
            alias="notificationSupportedByAgent",
            description="Indicates whether the device is capable of sending notifications. This field will be set by the agent (partner) on an incoming SYNC. If a device is not capable of generating notifications, the partner should set this flag to false. If a partner is not capable of calling ReportStateAndNotification to send notifications to Google, the partner should set this flag to false. If there is a user setting in the partner app to enable notifications and it is turned off, the partner should set this flag to false.",
        ),
    ] = None
    """
    Indicates whether the device is capable of sending notifications. This field will be set by the agent (partner) on an incoming SYNC. If a device is not capable of generating notifications, the partner should set this flag to false. If a partner is not capable of calling ReportStateAndNotification to send notifications to Google, the partner should set this flag to false. If there is a user setting in the partner app to enable notifications and it is turned off, the partner should set this flag to false.
    """

    opaque_custom_data: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="opaqueCustomData"),
        pydantic.Field(
            alias="opaqueCustomData",
            description="Store custom data for agent calls here. This will likely be short-lived -- we will replace this with calls to HGS. (Note: This may end up not temporary if we only need it for a couple partners -- more efficient to have it on a few users than require HGS reads for all users.",
        ),
    ] = None
    """
    Store custom data for agent calls here. This will likely be short-lived -- we will replace this with calls to HGS. (Note: This may end up not temporary if we only need it for a couple partners -- more efficient to have it on a few users than require HGS reads for all users.
    """

    operational_node_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="operationalNodeId"),
        pydantic.Field(
            alias="operationalNodeId",
            description="Operational CHIP Node ID that combines the fabric ID and node id in format of . (Hex format without 0x prefix, for example, 0F001234FA67AA39.1234ABCD1111DDDD).",
        ),
    ] = None
    """
    Operational CHIP Node ID that combines the fabric ID and node id in format of . (Hex format without 0x prefix, for example, 0F001234FA67AA39.1234ABCD1111DDDD).
    """

    other_device_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantVerticalsHomeautomationProtoAgentDeviceId]],
        FieldMetadata(alias="otherDeviceIds"),
        pydantic.Field(
            alias="otherDeviceIds",
            description="Other agent id + foreign id pairs associated with the device. This can be used to represent a group of devices (e.g. Sonos' bonded zone) as a single device, or a device that comes in through different sync flows (e.g. Newman with a Nest camera).",
        ),
    ] = None
    """
    Other agent id + foreign id pairs associated with the device. This can be used to represent a group of devices (e.g. Sonos' bonded zone) as a single device, or a device that comes in through different sync flows (e.g. Newman with a Nest camera).
    """

    other_device_sources: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataOtherDeviceSourcesItem]],
        FieldMetadata(alias="otherDeviceSources"),
        pydantic.Field(
            alias="otherDeviceSources",
            description="Additional device sources. This can be the result of the device being merged with other devices with a different source.",
        ),
    ] = None
    """
    Additional device sources. This can be the result of the device being merged with other devices with a different source.
    """

    parent_node: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="parentNode"),
        pydantic.Field(
            alias="parentNode",
            description="LINT.IfChange(home_graph_single_parent) At the moment, we just have a single string. In future this will expand with additional metadata from client or cloud execution data store. In today's 'tree' HomeGraph each object has a single parent. In the future this may have a mesh for complex cases -- zones, doors, etc -- so we make this a repeated element today. LINT.ThenChange(//depot/google3/assistant/assistant_server/settings/user_defined_actions/footprints/footprint_accessor.cc:home_graph_single_parent)",
        ),
    ] = None
    """
    LINT.IfChange(home_graph_single_parent) At the moment, we just have a single string. In future this will expand with additional metadata from client or cloud execution data store. In today's 'tree' HomeGraph each object has a single parent. In the future this may have a mesh for complex cases -- zones, doors, etc -- so we make this a repeated element today. LINT.ThenChange(//depot/google3/assistant/assistant_server/settings/user_defined_actions/footprints/footprint_accessor.cc:home_graph_single_parent)
    """

    parent_type: typing_extensions.Annotated[
        typing.Optional[typing.List[AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataParentTypeItem]],
        FieldMetadata(alias="parentType"),
        pydantic.Field(
            alias="parentType",
            description="The type of the parent. Currently only set for devices, to distinguish between structure and room parents. Items currently have only one parent, and entries after the first parent_type are ignored.",
        ),
    ] = None
    """
    The type of the parent. Currently only set for devices, to distinguish between structure and room parents. Items currently have only one parent, and entries after the first parent_type are ignored.
    """

    personalized_nicknames: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="personalizedNicknames"),
        pydantic.Field(
            alias="personalizedNicknames",
            description='User-given nicknames for an entity (e.g. "My house"). These nicknames are unique to the gaia user. Nickname in DeviceInfo is per-entity level nickname, while personalized_nicknames is per-user per-entity.',
        ),
    ] = None
    """
    User-given nicknames for an entity (e.g. "My house"). These nicknames are unique to the gaia user. Nickname in DeviceInfo is per-entity level nickname, while personalized_nicknames is per-user per-entity.
    """

    physical_location: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoPhysicalLocation],
        FieldMetadata(alias="physicalLocation"),
        pydantic.Field(alias="physicalLocation", description="Stores the location for the STRUCTURE type."),
    ] = None
    """
    Stores the location for the STRUCTURE type.
    """

    plural: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    We use this to determine if the synonyms matched in the aqua interpretation is plural. Then we will return disambiguate dialog or execute commands with all the targets.
    """

    primary_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="primaryName"),
        pydantic.Field(
            alias="primaryName",
            description='Which of the values was the original, user-provided name -- or our disambiguated, cleaned-up version of it. This is what we use in TTS when we need to identify an object that wasn\'t just spoken uniquely by the user -- in disambiguation dialogue, or in response to a collective interrogative (e.g. "what lights are on in the kitchen?")',
        ),
    ] = None
    """
    Which of the values was the original, user-provided name -- or our disambiguated, cleaned-up version of it. This is what we use in TTS when we need to identify an object that wasn't just spoken uniquely by the user -- in disambiguation dialogue, or in response to a collective interrogative (e.g. "what lights are on in the kitchen?")
    """

    report_state_status: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataReportStateStatus],
        FieldMetadata(alias="reportStateStatus"),
        pydantic.Field(
            alias="reportStateStatus", description="Whether device report state is out of sync with Query response."
        ),
    ] = None
    """
    Whether device report state is out of sync with Query response.
    """

    role_information: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoRoleInformation],
        FieldMetadata(alias="roleInformation"),
        pydantic.Field(
            alias="roleInformation",
            description="User's role information for this device. This will be used in Home Automation server to decide if user has authority to fulfill its request.",
        ),
    ] = None
    """
    User's role information for this device. This will be used in Home Automation server to decide if user has authority to fulfill its request.
    """

    routable_via_gcm: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="routableViaGcm"),
        pydantic.Field(
            alias="routableViaGcm",
            description="Only present for a target device. Indicates this target device is reachable by a local (AoGH) path via an AoGH device.",
        ),
    ] = None
    """
    Only present for a target device. Indicates this target device is reachable by a local (AoGH) path via an AoGH device.
    """

    saft_document: typing_extensions.Annotated[
        typing.Optional["NlpSaftDocument"],
        FieldMetadata(alias="saftDocument"),
        pydantic.Field(
            alias="saftDocument", description="SAFT Document with linguistic annotations for the primary device name."
        ),
    ] = None
    """
    SAFT Document with linguistic annotations for the primary device name.
    """

    smart_device_management_data: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoSmartDeviceManagementData],
        FieldMetadata(alias="smartDeviceManagementData"),
        pydantic.Field(
            alias="smartDeviceManagementData",
            description="Data needed for SDM (fleet management). See go/enterprise-id-in-assistant.",
        ),
    ] = None
    """
    Data needed for SDM (fleet management). See go/enterprise-id-in-assistant.
    """

    smart_home_features: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoSmartHomeFeatures],
        FieldMetadata(alias="smartHomeFeatures"),
        pydantic.Field(alias="smartHomeFeatures", description="SmartHome feature flags that may be enabled per-item."),
    ] = None
    """
    SmartHome feature flags that may be enabled per-item.
    """

    supported_structure_features: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoSupportedStructureFeatures],
        FieldMetadata(alias="supportedStructureFeatures"),
        pydantic.Field(
            alias="supportedStructureFeatures",
            description="The features that are available for a structure. Will only be populated if the item_type == STRUCTURE.",
        ),
    ] = None
    """
    The features that are available for a structure. Will only be populated if the item_type == STRUCTURE.
    """

    supported_traits_by_agent: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataSupportedTraits]],
        FieldMetadata(alias="supportedTraitsByAgent"),
        pydantic.Field(
            alias="supportedTraitsByAgent",
            description="Map from agent ID to supported traits. Some devices (e.g. Newman) have multiple agents, with each agent being associated with a specific set of traits. This could alternatively have been formatted as map as {trait, agent} pairs instead of the {agent, list of trait} pairs, but we retain this format to be consistent with HomeGraph's representation. In practice, a trait should only be paired with a single agent (i.e. we should not have two agents with the same trait in their value list). This field is optional and should only be provided if the item has multiple agents.",
        ),
    ] = None
    """
    Map from agent ID to supported traits. Some devices (e.g. Newman) have multiple agents, with each agent being associated with a specific set of traits. This could alternatively have been formatted as map as {trait, agent} pairs instead of the {agent, list of trait} pairs, but we retain this format to be consistent with HomeGraph's representation. In practice, a trait should only be paired with a single agent (i.e. we should not have two agents with the same trait in their value list). This field is optional and should only be provided if the item has multiple agents.
    """

    supports_direct_response: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="supportsDirectResponse"),
        pydantic.Field(
            alias="supportsDirectResponse",
            description="This device supports direct response -- if the device itself is issuing the query (which means it's also an assistant surface) we can return its payload directly rather than via cloud.",
        ),
    ] = None
    """
    This device supports direct response -- if the device itself is issuing the query (which means it's also an assistant surface) we can return its payload directly rather than via cloud.
    """

    target_device_signal_strengths: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, str]],
        FieldMetadata(alias="targetDeviceSignalStrengths"),
        pydantic.Field(
            alias="targetDeviceSignalStrengths",
            description="Only present for an AoGH device. HGS Device ID of a target device and the signal strength (RSSI in dB, higher is better) between that target device and the AoGH device. If this map is empty, there are no target devices reachable by this AoGH device.",
        ),
    ] = None
    """
    Only present for an AoGH device. HGS Device ID of a target device and the signal strength (RSSI in dB, higher is better) between that target device and the AoGH device. If this map is empty, there are no target devices reachable by this AoGH device.
    """

    tdss_update_timestamp: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tdssUpdateTimestamp"),
        pydantic.Field(
            alias="tdssUpdateTimestamp",
            description="The timestamp at which the TDSS map was last updated. This information is used to help determine which hub would be preferred if multiple hubs report the same reach-ability for a device.",
        ),
    ] = None
    """
    The timestamp at which the TDSS map was last updated. This information is used to help determine which hub would be preferred if multiple hubs report the same reach-ability for a device.
    """

    trait_routing_hints: typing_extensions.Annotated[
        typing.Optional[typing.List[HomeGraphCommonTraitRoutingHints]],
        FieldMetadata(alias="traitRoutingHints"),
        pydantic.Field(
            alias="traitRoutingHints",
            description='For SHED devices, some traits can only be executed on 3P cloud, e.g. "action.devices.traits.MediaInitiation", "action.devices.traits.Channel" go/shed-per-trait-routing',
        ),
    ] = None
    """
    For SHED devices, some traits can only be executed on 3P cloud, e.g. "action.devices.traits.MediaInitiation", "action.devices.traits.Channel" go/shed-per-trait-routing
    """

    trait_routing_table: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, HomeGraphCommonRoutingTable]],
        FieldMetadata(alias="traitRoutingTable"),
        pydantic.Field(
            alias="traitRoutingTable",
            description="Map from traits to routing table. Metadata includes preferred execution path per trait and, when Matter is preferred, which endpoint should be used for the trait.",
        ),
    ] = None
    """
    Map from traits to routing table. Metadata includes preferred execution path per trait and, when Matter is preferred, which endpoint should be used for the trait.
    """

    trait_to_attribute_protos: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, AssistantVerticalsHomeautomationProtoAttributes]],
        FieldMetadata(alias="traitToAttributeProtos"),
        pydantic.Field(
            alias="traitToAttributeProtos",
            description="Map of trait to a proto representing the attribute. This is different from the attributes field above which is represented as a struct. The attributes here are represented as protos and will require specific support per trait.",
        ),
    ] = None
    """
    Map of trait to a proto representing the attribute. This is different from the attributes field above which is represented as a struct. The attributes here are represented as protos and will require specific support per trait.
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    The item type, such as "action.devices.types.VACUUM" - to be used in triggering type-based actions, e.g. "start vacuuming": go/smarthome-type-based-actions.
    """

    user_defined_device_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="userDefinedDeviceType"),
        pydantic.Field(
            alias="userDefinedDeviceType",
            description="The priority order of speech targeting: 1. user_defined_device_type 2. derived_device_type 3. device_type",
        ),
    ] = None
    """
    The priority order of speech targeting: 1. user_defined_device_type 2. derived_device_type 3. device_type
    """

    voice_match_required: typing_extensions.Annotated[
        typing.Optional[AssistantVerticalsHomeautomationProtoHomeAutomationMetaDataVoiceMatchRequired],
        FieldMetadata(alias="voiceMatchRequired"),
        pydantic.Field(
            alias="voiceMatchRequired",
            description='Set to which level of voice match is needed. Enum based on string input from the partner in json sync. Values accepted: "none" (but in this case partners won\'t set it), "owner" [requires matching one of the creator gaia IDs], or "member" [any recognized voice \'enrolled\' on the device]. This may expand; only "owner" is in use for first partner, Tile.',
        ),
    ] = None
    """
    Set to which level of voice match is needed. Enum based on string input from the partner in json sync. Values accepted: "none" (but in this case partners won't set it), "owner" [requires matching one of the creator gaia IDs], or "member" [any recognized voice 'enrolled' on the device]. This may expand; only "owner" is in use for first partner, Tile.
    """

    will_report_state: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="willReportState"),
        pydantic.Field(
            alias="willReportState",
            description="This device will report state; we can query realtime state from local HGS rather than slow QUERY intent to the 3p cloud.",
        ),
    ] = None
    """
    This device will report state; we can query realtime state from local HGS rather than slow QUERY intent to the 3p cloud.
    """

    zone_name_saft_document: typing_extensions.Annotated[
        typing.Optional["NlpSaftDocument"],
        FieldMetadata(alias="zoneNameSaftDocument"),
        pydantic.Field(
            alias="zoneNameSaftDocument",
            description="SAFT Document with linguistic annotations for the zone name, if applicable.",
        ),
    ] = None
    """
    SAFT Document with linguistic annotations for the zone name, if applicable.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_saft_document import NlpSaftDocument

update_forward_refs(AssistantVerticalsHomeautomationProtoHomeAutomationMetaData, NlpSaftDocument=NlpSaftDocument)
