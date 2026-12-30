

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .part import Part


class Content(UniversalBaseModel):
    """
    Contains the multi-part content of a message.
    """

    parts: typing.Optional[typing.List[Part]] = pydantic.Field(default=None)
    """
    List of parts that constitute a single message. Each part may have
          a different IANA MIME type.
    """

    role: typing.Optional[str] = pydantic.Field(default=None)
    """
    Optional. The producer of the content. Must be either 'user' or 'model'. If not set, the service will default to 'user'.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
