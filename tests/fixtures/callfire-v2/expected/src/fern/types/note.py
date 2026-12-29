

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class Note(UniversalBaseModel):
    """
    Represents a note which can be added to a call
    """

    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000
    """

    text: typing.Optional[str] = pydantic.Field(default=None)
    """
    A text of a note
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
