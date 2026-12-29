

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AllocationConfig(UniversalBaseModel):
    """
    Definition of the details related to Allocation.

    Using this configuration tells Budget to use existing Allocation or create new allocation with given limit.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Explicit allocation id to be used. Can't be defined with `amount` field.
    """

    amount: typing.Optional[float] = pydantic.Field(default=None)
    """
    Amount used for new allocation. Can't be defined with `id` field.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
