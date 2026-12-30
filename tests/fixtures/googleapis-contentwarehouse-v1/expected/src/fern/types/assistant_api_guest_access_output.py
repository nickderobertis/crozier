

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_guest_access_output_guest_access_on_youtube import AssistantApiGuestAccessOutputGuestAccessOnYoutube


class AssistantApiGuestAccessOutput(UniversalBaseModel):
    """
    Access settings for guests.
    """

    guest_access_on_youtube: typing_extensions.Annotated[
        typing.Optional[AssistantApiGuestAccessOutputGuestAccessOnYoutube],
        FieldMetadata(alias="guestAccessOnYoutube"),
        pydantic.Field(alias="guestAccessOnYoutube"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
