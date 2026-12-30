

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_details_list import ErrorDetailsList
from .link_description_list import LinkDescriptionList


class Error(UniversalBaseModel):
    """
    The error details.
    """

    name: str = pydantic.Field()
    """
    The human-readable, unique name of the error.
    """

    message: str = pydantic.Field()
    """
    The message that describes the error.
    """

    debug_id: str = pydantic.Field()
    """
    The PayPal internal ID. Used for correlation purposes.
    """

    information_link: typing.Optional[str] = pydantic.Field(default=None)
    """
    The information link, or URI, that shows detailed information about this error for the developer.
    """

    details: typing.Optional[ErrorDetailsList] = None
    links: typing.Optional[LinkDescriptionList] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
