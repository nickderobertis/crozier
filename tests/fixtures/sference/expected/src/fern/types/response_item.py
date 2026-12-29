

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .response_error import ResponseError
from .response_incomplete_details import ResponseIncompleteDetails
from .response_item_object import ResponseItemObject
from .response_item_output_item import ResponseItemOutputItem
from .response_item_service_tier import ResponseItemServiceTier
from .response_item_status import ResponseItemStatus
from .response_usage import ResponseUsage


class ResponseItem(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    UUID of the inference request.
    """

    object: typing.Optional[ResponseItemObject] = None
    created_at: int = pydantic.Field()
    """
    Unix timestamp (seconds).
    """

    model: str
    status: ResponseItemStatus
    incomplete_details: typing.Optional[ResponseIncompleteDetails] = None
    output: typing.Optional[typing.List[ResponseItemOutputItem]] = None
    error: typing.Optional[ResponseError] = None
    usage: typing.Optional[ResponseUsage] = None
    service_tier: typing.Optional[ResponseItemServiceTier] = pydantic.Field(default=None)
    """
    Tier the request was served at.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
