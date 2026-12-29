

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2NamespacesNamespaceNotificationsResponseDataItem(UniversalBaseModel):
    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    dynamic string for humans to read
    """

    count: typing.Optional[int] = None
    level: typing.Optional[str] = pydantic.Field(default=None)
    """
    enum of the notification severity level (currently only 'warning' exists)
    """

    type: typing.Optional[str] = pydantic.Field(default=None)
    """
    one of many fixed values that can be used as by tools to categorize the notification
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
