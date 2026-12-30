

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .business_beneficial_owner_list import BusinessBeneficialOwnerList
from .individual_beneficial_owner_list import IndividualBeneficialOwnerList


class BeneficialOwners(UniversalBaseModel):
    """
    Beneficial owners of the entity.
    """

    individual_beneficial_owners: typing.Optional[IndividualBeneficialOwnerList] = None
    business_beneficial_owners: typing.Optional[BusinessBeneficialOwnerList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
