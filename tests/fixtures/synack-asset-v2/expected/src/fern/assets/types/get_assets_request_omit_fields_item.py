

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAssetsRequestOmitFieldsItem(enum.StrEnum):
    ALL = "ALL"
    RELATIONSHIPS = "relationships"
    EXTERNAL_RELATIONSHIPS = "externalRelationships"
    PORTS = "ports"
    NETWORKS = "networks"
    SCOPE_RULES = "scopeRules"
    BINARIES = "binaries"
    USER_ROLES = "userRoles"

    def visit(
        self,
        all_: typing.Callable[[], T_Result],
        relationships: typing.Callable[[], T_Result],
        external_relationships: typing.Callable[[], T_Result],
        ports: typing.Callable[[], T_Result],
        networks: typing.Callable[[], T_Result],
        scope_rules: typing.Callable[[], T_Result],
        binaries: typing.Callable[[], T_Result],
        user_roles: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAssetsRequestOmitFieldsItem.ALL:
            return all_()
        if self is GetAssetsRequestOmitFieldsItem.RELATIONSHIPS:
            return relationships()
        if self is GetAssetsRequestOmitFieldsItem.EXTERNAL_RELATIONSHIPS:
            return external_relationships()
        if self is GetAssetsRequestOmitFieldsItem.PORTS:
            return ports()
        if self is GetAssetsRequestOmitFieldsItem.NETWORKS:
            return networks()
        if self is GetAssetsRequestOmitFieldsItem.SCOPE_RULES:
            return scope_rules()
        if self is GetAssetsRequestOmitFieldsItem.BINARIES:
            return binaries()
        if self is GetAssetsRequestOmitFieldsItem.USER_ROLES:
            return user_roles()
