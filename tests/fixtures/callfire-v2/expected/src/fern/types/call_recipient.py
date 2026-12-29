

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .call_recipient_voice import CallRecipientVoice


class CallRecipient(UniversalBaseModel):
    """
    Recipient of a campaign action. Can be a phone number, contact, or contact list with attributes added to action. It is required to specify one of this values
    """

    attributes: typing.Optional[typing.Dict[str, str]] = pydantic.Field(default=None)
    """
    Map of user-defined string attributes associated with recipient
    """

    contact_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="contactId"),
        pydantic.Field(alias="contactId", description="An id of existing contact used as recipient"),
    ] = None
    """
    An id of existing contact used as recipient
    """

    dialplan_xml: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="dialplanXml"),
        pydantic.Field(
            alias="dialplanXml",
            description="An IVR xml document describing dialplan to setup an IVR broadcast. If dialplan is set there is no need to set live, machine and transfer sounds (or vice versa)",
        ),
    ] = None
    """
    An IVR xml document describing dialplan to setup an IVR broadcast. If dialplan is set there is no need to set live, machine and transfer sounds (or vice versa)
    """

    from_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="fromNumber"), pydantic.Field(alias="fromNumber", description="~")
    ] = None
    """
    ~
    """

    live_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="liveMessage"),
        pydantic.Field(
            alias="liveMessage",
            description="Text to be turned into a sound, this text will be played when the phone is answered",
        ),
    ] = None
    """
    Text to be turned into a sound, this text will be played when the phone is answered
    """

    live_message_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="liveMessageSoundId"),
        pydantic.Field(alias="liveMessageSoundId", description="An id of a sound file to play if phone is answered"),
    ] = None
    """
    An id of a sound file to play if phone is answered
    """

    machine_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="machineMessage"),
        pydantic.Field(
            alias="machineMessage",
            description="Text to be used to turn into sound, this text will be played when answering machine is detected",
        ),
    ] = None
    """
    Text to be used to turn into sound, this text will be played when answering machine is detected
    """

    machine_message_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="machineMessageSoundId"),
        pydantic.Field(
            alias="machineMessageSoundId", description="An id of a sound file to play if answering machine is detected"
        ),
    ] = None
    """
    An id of a sound file to play if answering machine is detected
    """

    phone_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="phoneNumber"),
        pydantic.Field(
            alias="phoneNumber",
            description="Recipient's phone number in E.164 format (11-digit) or short code. Example: 12132000384",
        ),
    ] = None
    """
    Recipient's phone number in E.164 format (11-digit) or short code. Example: 12132000384
    """

    transfer_digit: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transferDigit"),
        pydantic.Field(alias="transferDigit", description="A digit pressed to initiate the transfer"),
    ] = None
    """
    A digit pressed to initiate the transfer
    """

    transfer_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transferMessage"),
        pydantic.Field(
            alias="transferMessage",
            description="Text to be turned into sound, this text will be played when the transfer digit is played",
        ),
    ] = None
    """
    Text to be turned into sound, this text will be played when the transfer digit is played
    """

    transfer_message_sound_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="transferMessageSoundId"),
        pydantic.Field(
            alias="transferMessageSoundId", description="An id of a sound file to play if call is transferred"
        ),
    ] = None
    """
    An id of a sound file to play if call is transferred
    """

    transfer_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="transferNumber"),
        pydantic.Field(
            alias="transferNumber",
            description="Phone number in E.164 format (11-digit) to transfer the call to. Example: 12132000384",
        ),
    ] = None
    """
    Phone number in E.164 format (11-digit) to transfer the call to. Example: 12132000384
    """

    voice: typing.Optional[CallRecipientVoice] = pydantic.Field(default=None)
    """
    The voice to be used (MALE1, FEMALE1, FEMALE2, SPANISH1, FRENCHCANADIAN1)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
