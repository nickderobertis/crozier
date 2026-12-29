

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .model_out import ModelOut


class ModelsResponse(UniversalBaseModel):
    """
    Every selectable model, plus which one answers when none is chosen.
    """

    models: typing.List[ModelOut]
    default: str = pydantic.Field()
    """
    The key used when AskRequest.model is null.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
