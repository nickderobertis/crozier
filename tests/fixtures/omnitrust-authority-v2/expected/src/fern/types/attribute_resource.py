

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttributeResource(enum.StrEnum):
    CERTIFICATES = "certificates"
    CREDENTIALS = "credentials"
    AUTHORITIES = "authorities"
    ENTITIES = "entities"
    LOCATIONS = "locations"
    SECRETS = "secrets"

    def visit(
        self,
        certificates: typing.Callable[[], T_Result],
        credentials: typing.Callable[[], T_Result],
        authorities: typing.Callable[[], T_Result],
        entities: typing.Callable[[], T_Result],
        locations: typing.Callable[[], T_Result],
        secrets: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AttributeResource.CERTIFICATES:
            return certificates()
        if self is AttributeResource.CREDENTIALS:
            return credentials()
        if self is AttributeResource.AUTHORITIES:
            return authorities()
        if self is AttributeResource.ENTITIES:
            return entities()
        if self is AttributeResource.LOCATIONS:
            return locations()
        if self is AttributeResource.SECRETS:
            return secrets()
