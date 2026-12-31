

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.notification import Notification


class GetApiNotificationsResponse(UniversalBaseModel):
    notifications: typing.List[Notification]
    unread_count: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="unreadCount"),
        pydantic.Field(
            alias="unreadCount",
            description="Unread notifications in the whole table, not only the\nrows returned, after quiet hours and the per-type\nfilters.",
        ),
    ]
    """
    Unread notifications in the whole table, not only the
    rows returned, after quiet hours and the per-type
    filters.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
