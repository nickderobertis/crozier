

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .username_availability_reason import UsernameAvailabilityReason


class UsernameAvailability(UniversalBaseModel):
    available: bool
    normalized_username: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="normalizedUsername"),
        pydantic.Field(
            alias="normalizedUsername",
            description="The value that would actually be stored, after server-side normalisation.",
        ),
    ]
    """
    The value that would actually be stored, after server-side normalisation.
    """

    reason: typing.Optional[UsernameAvailabilityReason] = pydantic.Field(default=None)
    """
    Present only when `available` is `false`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
