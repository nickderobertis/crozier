

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EntityIdEntityType(enum.StrEnum):
    TENANT = "TENANT"
    CUSTOMER = "CUSTOMER"
    USER = "USER"
    DASHBOARD = "DASHBOARD"
    ASSET = "ASSET"
    DEVICE = "DEVICE"
    ALARM = "ALARM"
    RULE_CHAIN = "RULE_CHAIN"
    RULE_NODE = "RULE_NODE"
    ENTITY_VIEW = "ENTITY_VIEW"
    WIDGETS_BUNDLE = "WIDGETS_BUNDLE"
    WIDGET_TYPE = "WIDGET_TYPE"
    TENANT_PROFILE = "TENANT_PROFILE"
    DEVICE_PROFILE = "DEVICE_PROFILE"
    ASSET_PROFILE = "ASSET_PROFILE"
    API_USAGE_STATE = "API_USAGE_STATE"
    TB_RESOURCE = "TB_RESOURCE"
    OTA_PACKAGE = "OTA_PACKAGE"
    EDGE = "EDGE"
    RPC = "RPC"
    QUEUE = "QUEUE"
    NOTIFICATION_TARGET = "NOTIFICATION_TARGET"
    NOTIFICATION_TEMPLATE = "NOTIFICATION_TEMPLATE"
    NOTIFICATION_REQUEST = "NOTIFICATION_REQUEST"
    NOTIFICATION = "NOTIFICATION"
    NOTIFICATION_RULE = "NOTIFICATION_RULE"
    QUEUE_STATS = "QUEUE_STATS"
    OAUTH2CLIENT = "OAUTH2_CLIENT"
    DOMAIN = "DOMAIN"
    MOBILE_APP = "MOBILE_APP"
    MOBILE_APP_BUNDLE = "MOBILE_APP_BUNDLE"
    CALCULATED_FIELD = "CALCULATED_FIELD"
    JOB = "JOB"
    ADMIN_SETTINGS = "ADMIN_SETTINGS"
    AI_MODEL = "AI_MODEL"
    API_KEY = "API_KEY"

    def visit(
        self,
        tenant: typing.Callable[[], T_Result],
        customer: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
        dashboard: typing.Callable[[], T_Result],
        asset: typing.Callable[[], T_Result],
        device: typing.Callable[[], T_Result],
        alarm: typing.Callable[[], T_Result],
        rule_chain: typing.Callable[[], T_Result],
        rule_node: typing.Callable[[], T_Result],
        entity_view: typing.Callable[[], T_Result],
        widgets_bundle: typing.Callable[[], T_Result],
        widget_type: typing.Callable[[], T_Result],
        tenant_profile: typing.Callable[[], T_Result],
        device_profile: typing.Callable[[], T_Result],
        asset_profile: typing.Callable[[], T_Result],
        api_usage_state: typing.Callable[[], T_Result],
        tb_resource: typing.Callable[[], T_Result],
        ota_package: typing.Callable[[], T_Result],
        edge: typing.Callable[[], T_Result],
        rpc: typing.Callable[[], T_Result],
        queue: typing.Callable[[], T_Result],
        notification_target: typing.Callable[[], T_Result],
        notification_template: typing.Callable[[], T_Result],
        notification_request: typing.Callable[[], T_Result],
        notification: typing.Callable[[], T_Result],
        notification_rule: typing.Callable[[], T_Result],
        queue_stats: typing.Callable[[], T_Result],
        oauth2client: typing.Callable[[], T_Result],
        domain: typing.Callable[[], T_Result],
        mobile_app: typing.Callable[[], T_Result],
        mobile_app_bundle: typing.Callable[[], T_Result],
        calculated_field: typing.Callable[[], T_Result],
        job: typing.Callable[[], T_Result],
        admin_settings: typing.Callable[[], T_Result],
        ai_model: typing.Callable[[], T_Result],
        api_key: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EntityIdEntityType.TENANT:
            return tenant()
        if self is EntityIdEntityType.CUSTOMER:
            return customer()
        if self is EntityIdEntityType.USER:
            return user()
        if self is EntityIdEntityType.DASHBOARD:
            return dashboard()
        if self is EntityIdEntityType.ASSET:
            return asset()
        if self is EntityIdEntityType.DEVICE:
            return device()
        if self is EntityIdEntityType.ALARM:
            return alarm()
        if self is EntityIdEntityType.RULE_CHAIN:
            return rule_chain()
        if self is EntityIdEntityType.RULE_NODE:
            return rule_node()
        if self is EntityIdEntityType.ENTITY_VIEW:
            return entity_view()
        if self is EntityIdEntityType.WIDGETS_BUNDLE:
            return widgets_bundle()
        if self is EntityIdEntityType.WIDGET_TYPE:
            return widget_type()
        if self is EntityIdEntityType.TENANT_PROFILE:
            return tenant_profile()
        if self is EntityIdEntityType.DEVICE_PROFILE:
            return device_profile()
        if self is EntityIdEntityType.ASSET_PROFILE:
            return asset_profile()
        if self is EntityIdEntityType.API_USAGE_STATE:
            return api_usage_state()
        if self is EntityIdEntityType.TB_RESOURCE:
            return tb_resource()
        if self is EntityIdEntityType.OTA_PACKAGE:
            return ota_package()
        if self is EntityIdEntityType.EDGE:
            return edge()
        if self is EntityIdEntityType.RPC:
            return rpc()
        if self is EntityIdEntityType.QUEUE:
            return queue()
        if self is EntityIdEntityType.NOTIFICATION_TARGET:
            return notification_target()
        if self is EntityIdEntityType.NOTIFICATION_TEMPLATE:
            return notification_template()
        if self is EntityIdEntityType.NOTIFICATION_REQUEST:
            return notification_request()
        if self is EntityIdEntityType.NOTIFICATION:
            return notification()
        if self is EntityIdEntityType.NOTIFICATION_RULE:
            return notification_rule()
        if self is EntityIdEntityType.QUEUE_STATS:
            return queue_stats()
        if self is EntityIdEntityType.OAUTH2CLIENT:
            return oauth2client()
        if self is EntityIdEntityType.DOMAIN:
            return domain()
        if self is EntityIdEntityType.MOBILE_APP:
            return mobile_app()
        if self is EntityIdEntityType.MOBILE_APP_BUNDLE:
            return mobile_app_bundle()
        if self is EntityIdEntityType.CALCULATED_FIELD:
            return calculated_field()
        if self is EntityIdEntityType.JOB:
            return job()
        if self is EntityIdEntityType.ADMIN_SETTINGS:
            return admin_settings()
        if self is EntityIdEntityType.AI_MODEL:
            return ai_model()
        if self is EntityIdEntityType.API_KEY:
            return api_key()
