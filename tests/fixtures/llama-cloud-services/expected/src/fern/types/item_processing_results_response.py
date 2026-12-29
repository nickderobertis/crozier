

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .processing_result import ProcessingResult


class ItemProcessingResultsResponse(UniversalBaseModel):
    """
    Response containing all processing results for an item.
    """

    item_id: str = pydantic.Field()
    """
    ID of the source item
    """

    item_name: str = pydantic.Field()
    """
    Name of the source item
    """

    processing_results: typing.Optional[typing.List[ProcessingResult]] = pydantic.Field(default=None)
    """
    List of all processing operations performed on this item
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
