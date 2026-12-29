

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .structured_result_pages_item import StructuredResultPagesItem


class StructuredResult(UniversalBaseModel):
    pages: typing.List[StructuredResultPagesItem] = pydantic.Field()
    """
    List of structured pages or failed page entries
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(StructuredResult)
