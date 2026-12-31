

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTopicResourceType(enum.StrEnum):
    """
    The The available event topic resources types on the API. Is written in its plural form.
    """

    BLOBS = "blobs"
    ITEMS = "items"
    KEYS = "keys"
    KVPAIRS = "kvpairs"
    LOCATIONS = "locations"
    PRESENCES = "presences"
    SERVICES = "services"
    SPOTS = "spots"
    SUBSCRIPTIONS = "subscriptions"
    USERS = "users"

    def visit(
        self,
        blobs: typing.Callable[[], T_Result],
        items: typing.Callable[[], T_Result],
        keys: typing.Callable[[], T_Result],
        kvpairs: typing.Callable[[], T_Result],
        locations: typing.Callable[[], T_Result],
        presences: typing.Callable[[], T_Result],
        services: typing.Callable[[], T_Result],
        spots: typing.Callable[[], T_Result],
        subscriptions: typing.Callable[[], T_Result],
        users: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EventTopicResourceType.BLOBS:
            return blobs()
        if self is EventTopicResourceType.ITEMS:
            return items()
        if self is EventTopicResourceType.KEYS:
            return keys()
        if self is EventTopicResourceType.KVPAIRS:
            return kvpairs()
        if self is EventTopicResourceType.LOCATIONS:
            return locations()
        if self is EventTopicResourceType.PRESENCES:
            return presences()
        if self is EventTopicResourceType.SERVICES:
            return services()
        if self is EventTopicResourceType.SPOTS:
            return spots()
        if self is EventTopicResourceType.SUBSCRIPTIONS:
            return subscriptions()
        if self is EventTopicResourceType.USERS:
            return users()
