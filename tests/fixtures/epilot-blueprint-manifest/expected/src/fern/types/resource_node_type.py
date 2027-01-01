

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResourceNodeType(enum.StrEnum):
    """
    Type of the resource
    """

    DESIGNBUILDER = "designbuilder"
    JOURNEY = "journey"
    PRODUCT = "product"
    PRICE = "price"
    PRODUCT_RECOMMENDATION = "product_recommendation"
    COUPON = "coupon"
    TAX = "tax"
    AUTOMATION_FLOW = "automation_flow"
    ENTITY_MAPPING = "entity_mapping"
    FILE = "file"
    EMAILTEMPLATE = "emailtemplate"
    SCHEMA = "schema"
    SCHEMA_ATTRIBUTE = "schema_attribute"
    SCHEMA_CAPABILITY = "schema_capability"
    SCHEMA_GROUP = "schema_group"
    SCHEMA_GROUP_HEADLINE = "schema_group_headline"
    WORKFLOW_DEFINITION = "workflow_definition"
    CLOSING_REASON = "closing_reason"
    TAXONOMY_CLASSIFICATION = "taxonomy_classification"
    WEBHOOK = "webhook"
    INTEGRATION = "integration"
    DASHBOARD = "dashboard"
    INSIGHT = "insight"
    CUSTOM_VARIABLE = "custom_variable"
    USERGROUP = "usergroup"
    SAVED_VIEW = "saved_view"
    APP = "app"
    ROLE = "role"
    PORTAL_CONFIG = "portal_config"
    TARGET = "target"
    KANBAN = "kanban"
    VALIDATION_RULE = "validation_rule"
    FLOW_TEMPLATE = "flow_template"
    TAXONOMY = "taxonomy"
    NOTIFICATION_TEMPLATE = "notification_template"
    ENVIRONMENT_VARIABLE = "environment_variable"
    DATASOURCE = "datasource"
    FAMILY = "family"
    PERMISSION = "permission"

    def visit(
        self,
        designbuilder: typing.Callable[[], T_Result],
        journey: typing.Callable[[], T_Result],
        product: typing.Callable[[], T_Result],
        price: typing.Callable[[], T_Result],
        product_recommendation: typing.Callable[[], T_Result],
        coupon: typing.Callable[[], T_Result],
        tax: typing.Callable[[], T_Result],
        automation_flow: typing.Callable[[], T_Result],
        entity_mapping: typing.Callable[[], T_Result],
        file: typing.Callable[[], T_Result],
        emailtemplate: typing.Callable[[], T_Result],
        schema: typing.Callable[[], T_Result],
        schema_attribute: typing.Callable[[], T_Result],
        schema_capability: typing.Callable[[], T_Result],
        schema_group: typing.Callable[[], T_Result],
        schema_group_headline: typing.Callable[[], T_Result],
        workflow_definition: typing.Callable[[], T_Result],
        closing_reason: typing.Callable[[], T_Result],
        taxonomy_classification: typing.Callable[[], T_Result],
        webhook: typing.Callable[[], T_Result],
        integration: typing.Callable[[], T_Result],
        dashboard: typing.Callable[[], T_Result],
        insight: typing.Callable[[], T_Result],
        custom_variable: typing.Callable[[], T_Result],
        usergroup: typing.Callable[[], T_Result],
        saved_view: typing.Callable[[], T_Result],
        app: typing.Callable[[], T_Result],
        role: typing.Callable[[], T_Result],
        portal_config: typing.Callable[[], T_Result],
        target: typing.Callable[[], T_Result],
        kanban: typing.Callable[[], T_Result],
        validation_rule: typing.Callable[[], T_Result],
        flow_template: typing.Callable[[], T_Result],
        taxonomy: typing.Callable[[], T_Result],
        notification_template: typing.Callable[[], T_Result],
        environment_variable: typing.Callable[[], T_Result],
        datasource: typing.Callable[[], T_Result],
        family: typing.Callable[[], T_Result],
        permission: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResourceNodeType.DESIGNBUILDER:
            return designbuilder()
        if self is ResourceNodeType.JOURNEY:
            return journey()
        if self is ResourceNodeType.PRODUCT:
            return product()
        if self is ResourceNodeType.PRICE:
            return price()
        if self is ResourceNodeType.PRODUCT_RECOMMENDATION:
            return product_recommendation()
        if self is ResourceNodeType.COUPON:
            return coupon()
        if self is ResourceNodeType.TAX:
            return tax()
        if self is ResourceNodeType.AUTOMATION_FLOW:
            return automation_flow()
        if self is ResourceNodeType.ENTITY_MAPPING:
            return entity_mapping()
        if self is ResourceNodeType.FILE:
            return file()
        if self is ResourceNodeType.EMAILTEMPLATE:
            return emailtemplate()
        if self is ResourceNodeType.SCHEMA:
            return schema()
        if self is ResourceNodeType.SCHEMA_ATTRIBUTE:
            return schema_attribute()
        if self is ResourceNodeType.SCHEMA_CAPABILITY:
            return schema_capability()
        if self is ResourceNodeType.SCHEMA_GROUP:
            return schema_group()
        if self is ResourceNodeType.SCHEMA_GROUP_HEADLINE:
            return schema_group_headline()
        if self is ResourceNodeType.WORKFLOW_DEFINITION:
            return workflow_definition()
        if self is ResourceNodeType.CLOSING_REASON:
            return closing_reason()
        if self is ResourceNodeType.TAXONOMY_CLASSIFICATION:
            return taxonomy_classification()
        if self is ResourceNodeType.WEBHOOK:
            return webhook()
        if self is ResourceNodeType.INTEGRATION:
            return integration()
        if self is ResourceNodeType.DASHBOARD:
            return dashboard()
        if self is ResourceNodeType.INSIGHT:
            return insight()
        if self is ResourceNodeType.CUSTOM_VARIABLE:
            return custom_variable()
        if self is ResourceNodeType.USERGROUP:
            return usergroup()
        if self is ResourceNodeType.SAVED_VIEW:
            return saved_view()
        if self is ResourceNodeType.APP:
            return app()
        if self is ResourceNodeType.ROLE:
            return role()
        if self is ResourceNodeType.PORTAL_CONFIG:
            return portal_config()
        if self is ResourceNodeType.TARGET:
            return target()
        if self is ResourceNodeType.KANBAN:
            return kanban()
        if self is ResourceNodeType.VALIDATION_RULE:
            return validation_rule()
        if self is ResourceNodeType.FLOW_TEMPLATE:
            return flow_template()
        if self is ResourceNodeType.TAXONOMY:
            return taxonomy()
        if self is ResourceNodeType.NOTIFICATION_TEMPLATE:
            return notification_template()
        if self is ResourceNodeType.ENVIRONMENT_VARIABLE:
            return environment_variable()
        if self is ResourceNodeType.DATASOURCE:
            return datasource()
        if self is ResourceNodeType.FAMILY:
            return family()
        if self is ResourceNodeType.PERMISSION:
            return permission()
