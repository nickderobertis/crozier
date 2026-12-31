

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_publication_mutation_response_operation import ProviderPublicationMutationResponseOperation
from .provider_publication_status import ProviderPublicationStatus
from .relay_withdrawal_result import RelayWithdrawalResult


class ProviderPublicationMutationResponse(UniversalBaseModel):
    operation: ProviderPublicationMutationResponseOperation
    publication: ProviderPublicationStatus
    relay_withdrawal: RelayWithdrawalResult

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
