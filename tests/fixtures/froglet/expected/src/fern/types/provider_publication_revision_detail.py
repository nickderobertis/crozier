

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from .provider_publication_revision_summary import ProviderPublicationRevisionSummary
from .signed_publication_revision_v1 import SignedPublicationRevisionV1


class ProviderPublicationRevisionDetail(ProviderPublicationRevisionSummary):
    signed_revision: SignedPublicationRevisionV1

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
