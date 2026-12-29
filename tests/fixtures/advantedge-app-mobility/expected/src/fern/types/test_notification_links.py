

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .link_type import LinkType


class TestNotificationLinks(UniversalBaseModel):
    """
    Hyperlink related to the resource.
    """

    subscription: LinkType = pydantic.Field()
    """
    URI identifying the subscription for the test notification.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
