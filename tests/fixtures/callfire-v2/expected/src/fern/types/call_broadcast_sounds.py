

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .call_broadcast_sounds_dnc_sound_text_voice import CallBroadcastSoundsDncSoundTextVoice
from .call_broadcast_sounds_live_sound_text_voice import CallBroadcastSoundsLiveSoundTextVoice
from .call_broadcast_sounds_machine_sound_text_voice import CallBroadcastSoundsMachineSoundTextVoice
from .call_broadcast_sounds_transfer_sound_text_voice import CallBroadcastSoundsTransferSoundTextVoice


class CallBroadcastSounds(UniversalBaseModel):
    """
    A set of sounds assigned to a voice broadcast to play according to an answering machine configuration. You can add the existing sounds from the account's sound library or to provide a text which will be converted into a speech. There are four sound options available for a Voice Broadcast campaign
    """

    dnc_digit: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dncDigit"),
        pydantic.Field(alias="dncDigit", description="Digit pressed to place contact in DNC list"),
    ] = None
    """
    Digit pressed to place contact in DNC list
    """

    dnc_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="dncSoundId"),
        pydantic.Field(
            alias="dncSoundId",
            description="An id of sound file to play when recipient decided to opt out and pressed DNC digit",
        ),
    ] = None
    """
    An id of sound file to play when recipient decided to opt out and pressed DNC digit
    """

    dnc_sound_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dncSoundText"),
        pydantic.Field(
            alias="dncSoundText",
            description="Text to be turned into sound, plays to notify that Do Not Call digit has been pressed and inform your contact of their placement on the Do Not Call list",
        ),
    ] = None
    """
    Text to be turned into sound, plays to notify that Do Not Call digit has been pressed and inform your contact of their placement on the Do Not Call list
    """

    dnc_sound_text_voice: typing_extensions.Annotated[
        typing.Optional[CallBroadcastSoundsDncSoundTextVoice],
        FieldMetadata(alias="dncSoundTextVoice"),
        pydantic.Field(
            alias="dncSoundTextVoice",
            description="The voice to be used (MALE1, FEMALE1, FEMALE2, SPANISH1, FRENCHCANADIAN1)",
        ),
    ] = None
    """
    The voice to be used (MALE1, FEMALE1, FEMALE2, SPANISH1, FRENCHCANADIAN1)
    """

    live_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="liveSoundId"),
        pydantic.Field(alias="liveSoundId", description="An id of sound file to play if phone is answered"),
    ] = None
    """
    An id of sound file to play if phone is answered
    """

    live_sound_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="liveSoundText"),
        pydantic.Field(
            alias="liveSoundText",
            description="Text to be used to turned into a sound. This text will be played when the phone is answered",
        ),
    ] = None
    """
    Text to be used to turned into a sound. This text will be played when the phone is answered
    """

    live_sound_text_voice: typing_extensions.Annotated[
        typing.Optional[CallBroadcastSoundsLiveSoundTextVoice],
        FieldMetadata(alias="liveSoundTextVoice"),
        pydantic.Field(
            alias="liveSoundTextVoice",
            description="The voice to be used (MALE1, FEMALE1, FEMALE2, SPANISH1, FRENCHCANADIAN1) for a live sound",
        ),
    ] = None
    """
    The voice to be used (MALE1, FEMALE1, FEMALE2, SPANISH1, FRENCHCANADIAN1) for a live sound
    """

    machine_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="machineSoundId"),
        pydantic.Field(
            alias="machineSoundId", description="An id of a sound file to play if answering machine is detected"
        ),
    ] = None
    """
    An id of a sound file to play if answering machine is detected
    """

    machine_sound_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="machineSoundText"),
        pydantic.Field(
            alias="machineSoundText",
            description="Text to be turned into a sound. This text will be played when answering machine is detected",
        ),
    ] = None
    """
    Text to be turned into a sound. This text will be played when answering machine is detected
    """

    machine_sound_text_voice: typing_extensions.Annotated[
        typing.Optional[CallBroadcastSoundsMachineSoundTextVoice],
        FieldMetadata(alias="machineSoundTextVoice"),
        pydantic.Field(
            alias="machineSoundTextVoice",
            description="The voice to be used (MALE1, FEMALE1 , FEMALE2, SPANISH1, FRENCHCANADIAN1) for a machine sound",
        ),
    ] = None
    """
    The voice to be used (MALE1, FEMALE1 , FEMALE2, SPANISH1, FRENCHCANADIAN1) for a machine sound
    """

    transfer_digit: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transferDigit"),
        pydantic.Field(alias="transferDigit", description="Digit pressed to initiate a transfer"),
    ] = None
    """
    Digit pressed to initiate a transfer
    """

    transfer_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transferNumber"),
        pydantic.Field(
            alias="transferNumber",
            description="Phone number in E.164 format (11-digit) to transfer call to.  Example: 12132000384, 67076",
        ),
    ] = None
    """
    Phone number in E.164 format (11-digit) to transfer call to.  Example: 12132000384, 67076
    """

    transfer_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="transferSoundId"),
        pydantic.Field(alias="transferSoundId", description="An id of a file to play if call is transferred"),
    ] = None
    """
    An id of a file to play if call is transferred
    """

    transfer_sound_text: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transferSoundText"),
        pydantic.Field(
            alias="transferSoundText",
            description="Text to be turned into a sound. This text will be played when the transfer digit is played",
        ),
    ] = None
    """
    Text to be turned into a sound. This text will be played when the transfer digit is played
    """

    transfer_sound_text_voice: typing_extensions.Annotated[
        typing.Optional[CallBroadcastSoundsTransferSoundTextVoice],
        FieldMetadata(alias="transferSoundTextVoice"),
        pydantic.Field(
            alias="transferSoundTextVoice",
            description="The voice to be used (MALE1, FEMALE1, FEMALE2, SPANISH1, FRENCHCANADIAN1) for a sound transfer",
        ),
    ] = None
    """
    The voice to be used (MALE1, FEMALE1, FEMALE2, SPANISH1, FRENCHCANADIAN1) for a sound transfer
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
