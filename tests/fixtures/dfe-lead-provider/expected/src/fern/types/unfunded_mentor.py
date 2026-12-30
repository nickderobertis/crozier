

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .id_attribute import IdAttribute
from .unfunded_mentor_attributes import UnfundedMentorAttributes
from .unfunded_mentor_type import UnfundedMentorType


class UnfundedMentor(UniversalBaseModel):
    """
    An unfunded mentor
    """

    id: IdAttribute
    type: UnfundedMentorType = pydantic.Field()
    """
    The data type.
    """

    attributes: UnfundedMentorAttributes

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
