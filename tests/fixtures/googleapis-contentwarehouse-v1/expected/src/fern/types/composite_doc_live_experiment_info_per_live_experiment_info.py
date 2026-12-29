

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata


class CompositeDocLiveExperimentInfoPerLiveExperimentInfo(UniversalBaseModel):
    """
    Contains information for a live experiment.
    """

    experiment_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="experimentId"),
        pydantic.Field(alias="experimentId", description="ID of a live experiment."),
    ] = None
    """
    ID of a live experiment.
    """

    partial_cdoc: typing_extensions.Annotated[
        typing.Optional["CompositeDoc"],
        FieldMetadata(alias="partialCdoc"),
        pydantic.Field(alias="partialCdoc", description="Partial CDoc for a live experiment."),
    ] = None
    """
    Partial CDoc for a live experiment.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .composite_doc import CompositeDoc
from .composite_doc_live_experiment_info import CompositeDocLiveExperimentInfo

update_forward_refs(
    CompositeDocLiveExperimentInfoPerLiveExperimentInfo,
    CompositeDoc=CompositeDoc,
    CompositeDocLiveExperimentInfo=CompositeDocLiveExperimentInfo,
)
