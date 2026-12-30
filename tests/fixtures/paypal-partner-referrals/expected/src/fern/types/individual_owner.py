

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .individual_owner_type import IndividualOwnerType
from .person import Person


class IndividualOwner(Person):
    type: typing.Optional[IndividualOwnerType] = pydantic.Field(default=None)
    """
    The actual role of this user on the account, PRIMARY/SECONDARY.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
