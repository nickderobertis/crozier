

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .document_block import DocumentBlock


class DocumentBlockList(UniversalBaseModel):
    """
    A object with a data property that contains an array of up to limit document blocks. Each entry in the array is a separate document block object. If no more document block are available, the resulting array will be empty.
    """

    data: typing.Optional[typing.List[DocumentBlock]] = None
    total: typing.Optional[int] = None
    per_page: typing.Optional[int] = None
    current_page: typing.Optional[int] = None
    last_page: typing.Optional[int] = None
    prev_page_url: typing.Optional[str] = None
    next_page_url: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
