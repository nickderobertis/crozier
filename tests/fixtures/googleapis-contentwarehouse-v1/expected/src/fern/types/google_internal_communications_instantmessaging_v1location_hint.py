

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .google_internal_communications_instantmessaging_v1location_hint_format import (
    GoogleInternalCommunicationsInstantmessagingV1LocationHintFormat,
)


class GoogleInternalCommunicationsInstantmessagingV1LocationHint(UniversalBaseModel):
    """
    LocationHint is used to specify a location as well as format.
    """

    format: typing.Optional[GoogleInternalCommunicationsInstantmessagingV1LocationHintFormat] = pydantic.Field(
        default=None
    )
    """
    the format of location.
    """

    location: typing.Optional[str] = pydantic.Field(default=None)
    """
    Location is the location, provided in the format specified by format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
