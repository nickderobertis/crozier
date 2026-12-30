

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .ingestion_proposal import IngestionProposal
from .ingestion_run import IngestionRun


class IngestionRunBundle(UniversalBaseModel):
    """
    The reload-safe, deep-linkable read backing `/ingest?run=<id>`: the run + its proposals.
    """

    proposals: typing.Optional[typing.List[IngestionProposal]] = None
    run: IngestionRun

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
