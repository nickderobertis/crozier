

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .nlp_semantic_parsing_proto_actions_on_google_slot_value_single_value import (
    NlpSemanticParsingProtoActionsOnGoogleSlotValueSingleValue,
)


class NlpSemanticParsingProtoActionsOnGoogleSlotValue(UniversalBaseModel):
    """
    Contains one or more possible values.
    """

    values: typing.Optional[typing.List[NlpSemanticParsingProtoActionsOnGoogleSlotValueSingleValue]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
