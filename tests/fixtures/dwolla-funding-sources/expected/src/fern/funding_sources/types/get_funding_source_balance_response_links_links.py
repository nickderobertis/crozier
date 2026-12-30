

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_funding_source_balance_response_links_links_funding_source import (
    GetFundingSourceBalanceResponseLinksLinksFundingSource,
)
from .get_funding_source_balance_response_links_links_self import GetFundingSourceBalanceResponseLinksLinksSelf


class GetFundingSourceBalanceResponseLinksLinks(UniversalBaseModel):
    self_: typing_extensions.Annotated[
        typing.Optional[GetFundingSourceBalanceResponseLinksLinksSelf],
        FieldMetadata(alias="self"),
        pydantic.Field(alias="self"),
    ] = None
    funding_source: typing_extensions.Annotated[
        typing.Optional[GetFundingSourceBalanceResponseLinksLinksFundingSource],
        FieldMetadata(alias="funding-source"),
        pydantic.Field(alias="funding-source"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
