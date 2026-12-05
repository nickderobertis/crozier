

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .prediction_content_content import PredictionContentContent
from .prediction_content_type import PredictionContentType


class PredictionContent(UniversalBaseModel):
    """
    Static predicted output content, such as the content of a text file that is
    being regenerated.
    """

    type: PredictionContentType = pydantic.Field()
    """
    The type of the predicted content you want to provide. This type is
    currently always `content`.
    """

    content: PredictionContentContent = pydantic.Field()
    """
    The content that should be matched when generating a model response.
    If generated tokens would match this content, the entire model response
    can be returned much more quickly.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
