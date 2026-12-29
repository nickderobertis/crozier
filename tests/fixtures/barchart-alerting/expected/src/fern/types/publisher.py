

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .publisher_timing import PublisherTiming
from .publisher_type import PublisherType


class Publisher(UniversalBaseModel):
    """
    A "publisher" defines the rules for notification once an alert has been triggered. An alert can have multiple publishers.
    """

    publisher_id: typing.Optional[str] = None
    use_default_recipient: typing.Optional[bool] = None
    recipient: typing.Optional[str] = None
    format: typing.Optional[str] = None
    timing: typing.Optional[PublisherTiming] = None
    type: typing.Optional[PublisherType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
