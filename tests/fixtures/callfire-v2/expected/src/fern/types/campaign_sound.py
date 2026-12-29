

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .campaign_sound_status import CampaignSoundStatus


class CampaignSound(UniversalBaseModel):
    """
    Represents a sound recording from account's sound library which can be used in different API operations
    """

    created: typing.Optional[int] = pydantic.Field(default=None)
    """
    The time when the given resource was created, formatted in unix time milliseconds (read only). Example: 1473781817000 for Sat, 05 Jan 1985 14:03:37 GMT
    """

    duplicate: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True if the same sound file exists in a sound library of account
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    An id of a sound file
    """

    length_in_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="lengthInSeconds"),
        pydantic.Field(alias="lengthInSeconds", description="Length of a sound in seconds"),
    ] = None
    """
    Length of a sound in seconds
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    A name of a sound file
    """

    status: typing.Optional[CampaignSoundStatus] = pydantic.Field(default=None)
    """
    A current status of a sound, available values: UPLOAD - uploading is in progress, RECORDING - recording of sound is in progress, ACTIVE - sound is ready, FAILED, ARCHIVED - sound was archived, SCRUBBED - sound was scrubbed 
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
