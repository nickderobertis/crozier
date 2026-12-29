

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .business_entity import BusinessEntity
from .individual_owner_list import IndividualOwnerList


class Account(UniversalBaseModel):
    """
    Common account object to hold the account related details of the customer.
    """

    individual_owners: typing.Optional[IndividualOwnerList] = None
    business_entity: typing.Optional[BusinessEntity] = pydantic.Field(default=None)
    """
    Business entity of the account.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
