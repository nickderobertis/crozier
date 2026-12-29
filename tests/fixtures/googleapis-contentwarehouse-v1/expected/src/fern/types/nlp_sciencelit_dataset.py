

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_sciencelit_dataset_association import NlpSciencelitDatasetAssociation
from .research_science_search_reconciled_metadata import ResearchScienceSearchReconciledMetadata


class NlpSciencelitDataset(UniversalBaseModel):
    association: typing.Optional[NlpSciencelitDatasetAssociation] = None
    dataset_metadata: typing_extensions.Annotated[
        typing.Optional[ResearchScienceSearchReconciledMetadata],
        FieldMetadata(alias="datasetMetadata"),
        pydantic.Field(alias="datasetMetadata"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSciencelitDataset)
