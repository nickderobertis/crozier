

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .not_found_response_errors_item import NotFoundResponseErrorsItem


class NotFoundResponse(UniversalBaseModel):
    """
    The requested resource was not found.
    """

    errors: typing.Optional[typing.List[NotFoundResponseErrorsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
