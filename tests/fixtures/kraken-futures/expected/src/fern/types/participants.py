

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .participants_time_frame import ParticipantsTimeFrame


class Participants(UniversalBaseModel):
    id: typing.Optional[float] = pydantic.Field(default=None)
    """
    Unique identifier for the participant.
    """

    participant: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Details about the participant.
    """

    contract_type: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="contractType"),
        pydantic.Field(alias="contractType", description="Type of contract associated with the participant."),
    ] = None
    """
    Type of contract associated with the participant.
    """

    contract: typing.Optional[str] = pydantic.Field(default=None)
    """
    Contract details, nullable if not specified.
    """

    max_size: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxSize"),
        pydantic.Field(alias="maxSize", description="Maximum allowable size for the participant."),
    ] = None
    """
    Maximum allowable size for the participant.
    """

    max_position: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="maxPosition"),
        pydantic.Field(alias="maxPosition", description="Maximum position size for the participant."),
    ] = None
    """
    Maximum position size for the participant.
    """

    accept_long: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="acceptLong"),
        pydantic.Field(alias="acceptLong", description="Indicates if the participant accepts long positions."),
    ] = None
    """
    Indicates if the participant accepts long positions.
    """

    accept_short: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="acceptShort"),
        pydantic.Field(alias="acceptShort", description="Indicates if the participant accepts short positions."),
    ] = None
    """
    Indicates if the participant accepts short positions.
    """

    time_frame: typing_extensions.Annotated[
        typing.Optional[ParticipantsTimeFrame],
        FieldMetadata(alias="timeFrame"),
        pydantic.Field(alias="timeFrame", description="Time frame applicable for the participant."),
    ] = None
    """
    Time frame applicable for the participant.
    """

    enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Indicates if the participant is enabled.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
