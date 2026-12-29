

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class LlamaParseIgnoreOptions(UniversalBaseModel):
    ignore_diagonal_text: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to ignore diagonal text in the document
    """

    ignore_strikethrough_text: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to ignore strikethrough text in the document
    """

    ignore_text_in_image: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to ignore text that appears within images
    """

    ignore_hidden_text: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Whether to ignore hidden text in the document
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
