

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_logs_communication_fuzzy_ngram_match_log_type import AssistantLogsCommunicationFuzzyNgramMatchLogType


class AssistantLogsCommunicationFuzzyNgramMatchLog(UniversalBaseModel):
    """
    This is the log version of fuzzy ngram match results that's used for generating the best fuzzy match. Next ID: 3
    """

    relative_cost: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="relativeCost"), pydantic.Field(alias="relativeCost")
    ] = None
    type: typing.Optional[AssistantLogsCommunicationFuzzyNgramMatchLogType] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
