

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rot_image_error import RotImageError
from .rot_slot import RotSlot


class RotState_V2(UniversalBaseModel):
    state: typing.Literal["v2"] = "v2"
    active: RotSlot
    pending_persistent_boot_preference: typing.Optional[RotSlot] = None
    persistent_boot_preference: RotSlot
    slot_a_sha3256digest: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="slot_a_sha3_256_digest"),
        pydantic.Field(alias="slot_a_sha3_256_digest"),
    ] = None
    slot_b_sha3256digest: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="slot_b_sha3_256_digest"),
        pydantic.Field(alias="slot_b_sha3_256_digest"),
    ] = None
    transient_boot_preference: typing.Optional[RotSlot] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RotState_CommunicationFailed(UniversalBaseModel):
    state: typing.Literal["communication_failed"] = "communication_failed"
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class RotState_V3(UniversalBaseModel):
    state: typing.Literal["v3"] = "v3"
    active: RotSlot
    pending_persistent_boot_preference: typing.Optional[RotSlot] = None
    persistent_boot_preference: RotSlot
    slot_a_error: typing.Optional[RotImageError] = None
    slot_a_fwid: str
    slot_b_error: typing.Optional[RotImageError] = None
    slot_b_fwid: str
    stage0error: typing_extensions.Annotated[
        typing.Optional[RotImageError], FieldMetadata(alias="stage0_error"), pydantic.Field(alias="stage0_error")
    ] = None
    stage0fwid: typing_extensions.Annotated[
        str, FieldMetadata(alias="stage0_fwid"), pydantic.Field(alias="stage0_fwid")
    ]
    stage0next_error: typing.Optional[RotImageError] = None
    stage0next_fwid: str
    transient_boot_preference: typing.Optional[RotSlot] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


RotState = typing_extensions.Annotated[
    typing.Union[RotState_V2, RotState_CommunicationFailed, RotState_V3], pydantic.Field(discriminator="state")
]
