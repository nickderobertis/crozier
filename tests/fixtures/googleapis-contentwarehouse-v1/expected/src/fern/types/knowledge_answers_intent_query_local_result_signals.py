

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .quality_salient_terms_salient_term_set import QualitySalientTermsSalientTermSet


class KnowledgeAnswersIntentQueryLocalResultSignals(UniversalBaseModel):
    """
    A message that stores signals relating to a Local result.
    """

    gcid_intent: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="gcidIntent"),
        pydantic.Field(
            alias="gcidIntent", description="Geo intents corresponding to the gcids obtained from the Local result."
        ),
    ] = None
    """
    Geo intents corresponding to the gcids obtained from the Local result.
    """

    salient_term_set: typing_extensions.Annotated[
        typing.Optional[QualitySalientTermsSalientTermSet],
        FieldMetadata(alias="salientTermSet"),
        pydantic.Field(
            alias="salientTermSet",
            description="Salient terms associated with this Local result based on the result gcids.",
        ),
    ] = None
    """
    Salient terms associated with this Local result based on the result gcids.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(KnowledgeAnswersIntentQueryLocalResultSignals)
