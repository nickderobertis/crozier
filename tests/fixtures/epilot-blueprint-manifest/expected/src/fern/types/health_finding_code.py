

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthFindingCode(enum.StrEnum):
    MISSING_IN_DESTINATION = "missing_in_destination"
    FETCH_ERROR = "fetch_error"
    NO_READBACK = "no_readback"
    UNREPLACED_SOURCE_REFERENCE = "unreplaced_source_reference"
    BROKEN_INTERNAL_REFERENCE = "broken_internal_reference"
    DROPPED_AT_INSTALL = "dropped_at_install"
    ORPHANED_GROUP_REFERENCE = "orphaned_group_reference"
    UUID_GROUP_LABEL = "uuid_group_label"
    UNREACHABLE_ATTRIBUTE_PURPOSE = "unreachable_attribute_purpose"
    DUPLICATE_ATTRIBUTE_NAME = "duplicate_attribute_name"
    DUPLICATE_HEADLINE = "duplicate_headline"
    BROKEN_MAPPING_REFERENCE = "broken_mapping_reference"
    STALE_MAPPING_VERSION = "stale_mapping_version"
    MAPPING_SLOT_MISMATCH = "mapping_slot_mismatch"
    MAPPING_PARITY_MISMATCH = "mapping_parity_mismatch"
    STALE_LINEAGE = "stale_lineage"
    BROKEN_TRIGGER_REFERENCE = "broken_trigger_reference"
    BROKEN_ACTION_REFERENCE = "broken_action_reference"
    BROKEN_WORKFLOW_STEP = "broken_workflow_step"
    INVALID_MAPPING_TARGET = "invalid_mapping_target"
    INVALID_MAPPING_SOURCE = "invalid_mapping_source"
    INVALID_MAPPING_VERSION = "invalid_mapping_version"
    UNKNOWN_MAPPING_ATTRIBUTE = "unknown_mapping_attribute"
    WORKFLOW_EDGE_LIMIT = "workflow_edge_limit"
    DEAD_PURPOSE_REFERENCE = "dead_purpose_reference"
    BROKEN_PORTAL_REFERENCE = "broken_portal_reference"
    ORPHANED_PORTAL_BLOCK = "orphaned_portal_block"
    BROKEN_CLOSING_REASON = "broken_closing_reason"
    BROKEN_JOURNEY_SETTINGS = "broken_journey_settings"
    UNRESOLVED_ASSIGNEE = "unresolved_assignee"
    CURRENT_WRITE_INVALID = "current_write_invalid"
    DUPLICATE_LIVE_RESOURCE = "duplicate_live_resource"
    MISSING_FILE_CONTENT = "missing_file_content"
    FILE_ETAG_MISMATCH = "file_etag_mismatch"
    INCOMPLETE_WEBHOOK = "incomplete_webhook"
    BROKEN_TEMPLATE_REFERENCE = "broken_template_reference"
    ORPHANED_PRICE = "orphaned_price"
    DUPLICATE_PRICE = "duplicate_price"
    INACTIVE_PRICE_IN_USE = "inactive_price_in_use"
    CROSS_ORG_REFERENCE = "cross_org_reference"

    def visit(
        self,
        missing_in_destination: typing.Callable[[], T_Result],
        fetch_error: typing.Callable[[], T_Result],
        no_readback: typing.Callable[[], T_Result],
        unreplaced_source_reference: typing.Callable[[], T_Result],
        broken_internal_reference: typing.Callable[[], T_Result],
        dropped_at_install: typing.Callable[[], T_Result],
        orphaned_group_reference: typing.Callable[[], T_Result],
        uuid_group_label: typing.Callable[[], T_Result],
        unreachable_attribute_purpose: typing.Callable[[], T_Result],
        duplicate_attribute_name: typing.Callable[[], T_Result],
        duplicate_headline: typing.Callable[[], T_Result],
        broken_mapping_reference: typing.Callable[[], T_Result],
        stale_mapping_version: typing.Callable[[], T_Result],
        mapping_slot_mismatch: typing.Callable[[], T_Result],
        mapping_parity_mismatch: typing.Callable[[], T_Result],
        stale_lineage: typing.Callable[[], T_Result],
        broken_trigger_reference: typing.Callable[[], T_Result],
        broken_action_reference: typing.Callable[[], T_Result],
        broken_workflow_step: typing.Callable[[], T_Result],
        invalid_mapping_target: typing.Callable[[], T_Result],
        invalid_mapping_source: typing.Callable[[], T_Result],
        invalid_mapping_version: typing.Callable[[], T_Result],
        unknown_mapping_attribute: typing.Callable[[], T_Result],
        workflow_edge_limit: typing.Callable[[], T_Result],
        dead_purpose_reference: typing.Callable[[], T_Result],
        broken_portal_reference: typing.Callable[[], T_Result],
        orphaned_portal_block: typing.Callable[[], T_Result],
        broken_closing_reason: typing.Callable[[], T_Result],
        broken_journey_settings: typing.Callable[[], T_Result],
        unresolved_assignee: typing.Callable[[], T_Result],
        current_write_invalid: typing.Callable[[], T_Result],
        duplicate_live_resource: typing.Callable[[], T_Result],
        missing_file_content: typing.Callable[[], T_Result],
        file_etag_mismatch: typing.Callable[[], T_Result],
        incomplete_webhook: typing.Callable[[], T_Result],
        broken_template_reference: typing.Callable[[], T_Result],
        orphaned_price: typing.Callable[[], T_Result],
        duplicate_price: typing.Callable[[], T_Result],
        inactive_price_in_use: typing.Callable[[], T_Result],
        cross_org_reference: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthFindingCode.MISSING_IN_DESTINATION:
            return missing_in_destination()
        if self is HealthFindingCode.FETCH_ERROR:
            return fetch_error()
        if self is HealthFindingCode.NO_READBACK:
            return no_readback()
        if self is HealthFindingCode.UNREPLACED_SOURCE_REFERENCE:
            return unreplaced_source_reference()
        if self is HealthFindingCode.BROKEN_INTERNAL_REFERENCE:
            return broken_internal_reference()
        if self is HealthFindingCode.DROPPED_AT_INSTALL:
            return dropped_at_install()
        if self is HealthFindingCode.ORPHANED_GROUP_REFERENCE:
            return orphaned_group_reference()
        if self is HealthFindingCode.UUID_GROUP_LABEL:
            return uuid_group_label()
        if self is HealthFindingCode.UNREACHABLE_ATTRIBUTE_PURPOSE:
            return unreachable_attribute_purpose()
        if self is HealthFindingCode.DUPLICATE_ATTRIBUTE_NAME:
            return duplicate_attribute_name()
        if self is HealthFindingCode.DUPLICATE_HEADLINE:
            return duplicate_headline()
        if self is HealthFindingCode.BROKEN_MAPPING_REFERENCE:
            return broken_mapping_reference()
        if self is HealthFindingCode.STALE_MAPPING_VERSION:
            return stale_mapping_version()
        if self is HealthFindingCode.MAPPING_SLOT_MISMATCH:
            return mapping_slot_mismatch()
        if self is HealthFindingCode.MAPPING_PARITY_MISMATCH:
            return mapping_parity_mismatch()
        if self is HealthFindingCode.STALE_LINEAGE:
            return stale_lineage()
        if self is HealthFindingCode.BROKEN_TRIGGER_REFERENCE:
            return broken_trigger_reference()
        if self is HealthFindingCode.BROKEN_ACTION_REFERENCE:
            return broken_action_reference()
        if self is HealthFindingCode.BROKEN_WORKFLOW_STEP:
            return broken_workflow_step()
        if self is HealthFindingCode.INVALID_MAPPING_TARGET:
            return invalid_mapping_target()
        if self is HealthFindingCode.INVALID_MAPPING_SOURCE:
            return invalid_mapping_source()
        if self is HealthFindingCode.INVALID_MAPPING_VERSION:
            return invalid_mapping_version()
        if self is HealthFindingCode.UNKNOWN_MAPPING_ATTRIBUTE:
            return unknown_mapping_attribute()
        if self is HealthFindingCode.WORKFLOW_EDGE_LIMIT:
            return workflow_edge_limit()
        if self is HealthFindingCode.DEAD_PURPOSE_REFERENCE:
            return dead_purpose_reference()
        if self is HealthFindingCode.BROKEN_PORTAL_REFERENCE:
            return broken_portal_reference()
        if self is HealthFindingCode.ORPHANED_PORTAL_BLOCK:
            return orphaned_portal_block()
        if self is HealthFindingCode.BROKEN_CLOSING_REASON:
            return broken_closing_reason()
        if self is HealthFindingCode.BROKEN_JOURNEY_SETTINGS:
            return broken_journey_settings()
        if self is HealthFindingCode.UNRESOLVED_ASSIGNEE:
            return unresolved_assignee()
        if self is HealthFindingCode.CURRENT_WRITE_INVALID:
            return current_write_invalid()
        if self is HealthFindingCode.DUPLICATE_LIVE_RESOURCE:
            return duplicate_live_resource()
        if self is HealthFindingCode.MISSING_FILE_CONTENT:
            return missing_file_content()
        if self is HealthFindingCode.FILE_ETAG_MISMATCH:
            return file_etag_mismatch()
        if self is HealthFindingCode.INCOMPLETE_WEBHOOK:
            return incomplete_webhook()
        if self is HealthFindingCode.BROKEN_TEMPLATE_REFERENCE:
            return broken_template_reference()
        if self is HealthFindingCode.ORPHANED_PRICE:
            return orphaned_price()
        if self is HealthFindingCode.DUPLICATE_PRICE:
            return duplicate_price()
        if self is HealthFindingCode.INACTIVE_PRICE_IN_USE:
            return inactive_price_in_use()
        if self is HealthFindingCode.CROSS_ORG_REFERENCE:
            return cross_org_reference()
