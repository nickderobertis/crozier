

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .quality_dialog_manager_local_intent_options_intent_item import QualityDialogManagerLocalIntentOptionsIntentItem


class QualityDialogManagerLocalIntentOptions(UniversalBaseModel):
    intent: typing.Optional[typing.List[QualityDialogManagerLocalIntentOptionsIntentItem]] = pydantic.Field(
        default=None
    )
    """
    LINT.ThenChange( //depot/google3/googledata/nlp/generation/messages/assistant/\\ dialog_LOCAL_LocalAssistantSchema/\\ dialog.LOCAL.LocalAssistantSchema_zxx.genx.textpb, //depot/google3/quality/dialog_manager/verticals/local/assistant/\\ suggestion_chip_util.cc)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
