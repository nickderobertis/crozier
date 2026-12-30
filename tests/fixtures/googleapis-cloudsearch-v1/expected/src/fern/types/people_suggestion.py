

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .person import Person


class PeopleSuggestion(UniversalBaseModel):
    """
    This field contains information about the person being suggested.
    """

    person: typing.Optional[Person] = pydantic.Field(default=None)
    """
    Suggested person. All fields of the person object might not be populated.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
