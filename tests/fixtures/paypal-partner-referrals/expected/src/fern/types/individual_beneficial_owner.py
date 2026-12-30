

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .percentage import Percentage
from .person import Person


class IndividualBeneficialOwner(Person):
    percentage_of_ownership: typing.Optional[Percentage] = pydantic.Field(default=None)
    """
    The percentage of shares this person owns in the company.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
