

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .nlp_semantic_parsing_models_device import NlpSemanticParsingModelsDevice


class NlpSemanticParsingModelsOnDevice(UniversalBaseModel):
    """
    OnDevice describes the device(s) to perform an action. This message type can be imported in action messages as an argument.
    """

    device: typing.Optional[typing.List[NlpSemanticParsingModelsDevice]] = pydantic.Field(default=None)
    """
    The device(s) to perform an action.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(NlpSemanticParsingModelsOnDevice)
