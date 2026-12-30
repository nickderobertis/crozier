

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs


class NlpSemanticParsingProtoActionsOnGoogleSlotMap(UniversalBaseModel):
    """
    Oneof doesn't allow maps, this message is used to inject map as a possible value into Slot.
    """

    slots: typing.Optional[typing.Dict[str, "NlpSemanticParsingProtoActionsOnGoogleAogSlot"]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_proto_actions_on_google_aog_slot import NlpSemanticParsingProtoActionsOnGoogleAogSlot
from .nlp_semantic_parsing_proto_actions_on_google_slot_list import NlpSemanticParsingProtoActionsOnGoogleSlotList

update_forward_refs(
    NlpSemanticParsingProtoActionsOnGoogleSlotMap,
    NlpSemanticParsingProtoActionsOnGoogleAogSlot=NlpSemanticParsingProtoActionsOnGoogleAogSlot,
    NlpSemanticParsingProtoActionsOnGoogleSlotList=NlpSemanticParsingProtoActionsOnGoogleSlotList,
)
