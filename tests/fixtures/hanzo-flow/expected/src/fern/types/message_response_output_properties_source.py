

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class MessageResponseOutputPropertiesSource(UniversalBaseModel):
    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    The id of the source component.
    """

    display_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The display name of the source component.
    """

    source: typing.Optional[str] = pydantic.Field(default=None)
    """
    The source of the message. Normally used to display the model name (e.g. 'gpt-4o')
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
