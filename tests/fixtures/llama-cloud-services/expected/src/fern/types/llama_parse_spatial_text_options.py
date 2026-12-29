

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .llama_parse_pages import LlamaParsePages


class LlamaParseSpatialTextOptions(UniversalBaseModel):
    preserve_layout_alignment_across_pages: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Preserve text alignment across page boundaries
    """

    preserve_very_small_text: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Include very small text in spatial output
    """

    do_not_unroll_columns: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Keep column structure intact without unrolling
    """

    pages: typing.Optional[LlamaParsePages] = pydantic.Field(default=None)
    """
    Page formatting options for spatial text
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
