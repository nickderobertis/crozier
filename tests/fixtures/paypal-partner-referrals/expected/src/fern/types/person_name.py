

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .name import Name
from .person_name_type import PersonNameType


class PersonName(Name):
    type: PersonNameType = pydantic.Field()
    """
    The type of name. Currently supported values are: `LEGAL`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
