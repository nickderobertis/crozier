

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .search_policy_rankable_sensitivity_attentional_entity_ae_origin import (
    SearchPolicyRankableSensitivityAttentionalEntityAeOrigin,
)


class SearchPolicyRankableSensitivityAttentionalEntity(UniversalBaseModel):
    """
    Attentional entities (AE) can be pulled from arguments of interpretations, entities annotated by Aqua or QRef annotators, and entities mentioned in Assistant's response and annotated by the fulfillment logic (see https://g3doc.corp.google.com/quality/dialog_manager/attentional_entities/g3doc/overview.md#overview). Sensitivity of AEs can be marked by (1) feature developers in a Monastery frame, (2) code to infer the sensitivity from Argument provenance, and (3) entity annotators, such as Aqua annotator and QRef annotator. See go/sensitive-ae.
    """

    ae_origin: typing_extensions.Annotated[
        typing.Optional[SearchPolicyRankableSensitivityAttentionalEntityAeOrigin],
        FieldMetadata(alias="aeOrigin"),
        pydantic.Field(alias="aeOrigin"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
