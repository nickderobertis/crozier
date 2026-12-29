

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .accept_claim_type_list import AcceptClaimTypeList


class AcceptClaimResponseOptions(UniversalBaseModel):
    """
    The allowed response options when the merchant is accepting the claim.
    """

    accept_claim_types: typing.Optional[AcceptClaimTypeList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
