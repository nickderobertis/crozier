

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .person import Person


class StructuredResult(UniversalBaseModel):
    """
    Structured results that are returned as part of search request.
    """

    person: typing.Optional[Person] = pydantic.Field(default=None)
    """
    Representation of a person
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
