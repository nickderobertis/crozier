

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantPfrDeviceRdMetadata(UniversalBaseModel):
    device_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="deviceName"), pydantic.Field(alias="deviceName")
    ] = None
    device_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="deviceTypes"), pydantic.Field(alias="deviceTypes")
    ] = None
    effective_arg_span_length: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="effectiveArgSpanLength"),
        pydantic.Field(alias="effectiveArgSpanLength"),
    ] = None
    has_ambiguous_resolutions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasAmbiguousResolutions"),
        pydantic.Field(
            alias="hasAmbiguousResolutions",
            description="True if there are more than one possible resolutions to the RD.",
        ),
    ] = None
    """
    True if there are more than one possible resolutions to the RD.
    """

    has_resolved_device_id: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="hasResolvedDeviceId"),
        pydantic.Field(
            alias="hasResolvedDeviceId",
            description='True if there\'s at least one device id that gets resolved. Note this is different from is_grounded = true: it is possible that is_grounded = false (num_grounded_args =0) but there is resolved device ids. E.g.: "turn on the blue light" Power_on(device_object = [d1, d2]:RD(category=DeviceObject(name=\'blue light\')) where there are "blue light 1" and "blue light 2" hence two resolved device ids. But since the quantifier is single, GB can\'t resolve the ambiguity and would set num_grounded_args = 0 to indicate such unresolved ambiguity.',
        ),
    ] = None
    """
    True if there's at least one device id that gets resolved. Note this is different from is_grounded = true: it is possible that is_grounded = false (num_grounded_args =0) but there is resolved device ids. E.g.: "turn on the blue light" Power_on(device_object = [d1, d2]:RD(category=DeviceObject(name='blue light')) where there are "blue light 1" and "blue light 2" hence two resolved device ids. But since the quantifier is single, GB can't resolve the ambiguity and would set num_grounded_args = 0 to indicate such unresolved ambiguity.
    """

    room_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="roomName"), pydantic.Field(alias="roomName")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
