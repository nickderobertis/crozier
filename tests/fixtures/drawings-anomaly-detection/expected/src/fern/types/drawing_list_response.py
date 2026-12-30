

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .drawing_response import DrawingResponse


class DrawingListResponse(UniversalBaseModel):
    """
    Response model for listing multiple drawings.
    """

    drawings: typing.List[DrawingResponse]
    page: int = pydantic.Field()
    """
    Current page number
    """

    page_size: int = pydantic.Field()
    """
    Number of items per page
    """

    total_count: int
    total_pages: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
