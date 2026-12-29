

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_attribute import IdAttribute
from .school_attributes import SchoolAttributes
from .school_type import SchoolType


class School(UniversalBaseModel):
    """
    The data attributes associated with a school
    """

    id: IdAttribute
    type: SchoolType = pydantic.Field()
    """
    The data type.
    """

    attributes: SchoolAttributes

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
