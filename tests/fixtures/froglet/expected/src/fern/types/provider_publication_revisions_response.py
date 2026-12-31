

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .provider_publication_revision_summary import ProviderPublicationRevisionSummary


class ProviderPublicationRevisionsResponse(UniversalBaseModel):
    revisions: typing.List[ProviderPublicationRevisionSummary]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
