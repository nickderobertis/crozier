

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_customer_bank_funding_source_with_account_numbers_links_on_demand_authorization import (
    CreateCustomerBankFundingSourceWithAccountNumbersLinksOnDemandAuthorization,
)


class CreateCustomerBankFundingSourceWithAccountNumbersLinks(UniversalBaseModel):
    on_demand_authorization: typing_extensions.Annotated[
        typing.Optional[CreateCustomerBankFundingSourceWithAccountNumbersLinksOnDemandAuthorization],
        FieldMetadata(alias="on-demand-authorization"),
        pydantic.Field(alias="on-demand-authorization"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
