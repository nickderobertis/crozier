

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rot_image_error import RotImageError
from .rot_slot import RotSlot


class RotStateV3(UniversalBaseModel):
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
