

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .structured_result_page_items_item import StructuredResultPageItemsItem


class StructuredResultPage(UniversalBaseModel):
    page_number: int = pydantic.Field()
    """
    Page number of the document
    """

    items: typing.List[StructuredResultPageItemsItem] = pydantic.Field()
    """
    List of structured items on the page
    """

    success: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Success indicator
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(StructuredResultPage)
