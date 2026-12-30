

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .create_customer_exchange_funding_source_links_exchange import CreateCustomerExchangeFundingSourceLinksExchange
from .create_customer_exchange_funding_source_links_on_demand_authorization import (
    CreateCustomerExchangeFundingSourceLinksOnDemandAuthorization,
)


class CreateCustomerExchangeFundingSourceLinks(UniversalBaseModel):
    exchange: CreateCustomerExchangeFundingSourceLinksExchange
    on_demand_authorization: typing_extensions.Annotated[
        typing.Optional[CreateCustomerExchangeFundingSourceLinksOnDemandAuthorization],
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
