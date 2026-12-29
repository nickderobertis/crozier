

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .accept_claim_response_options import AcceptClaimResponseOptions
from .acknowledge_return_item_response_options import AcknowledgeReturnItemResponseOptions
from .make_offer_response_options import MakeOfferResponseOptions


class AllowedResponseOptions(UniversalBaseModel):
    """
    The allowed response options for the buyer/seller update actions.
    """

    acknowledge_return_item: typing.Optional[AcknowledgeReturnItemResponseOptions] = None
    accept_claim: typing.Optional[AcceptClaimResponseOptions] = None
    make_offer: typing.Optional[MakeOfferResponseOptions] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
