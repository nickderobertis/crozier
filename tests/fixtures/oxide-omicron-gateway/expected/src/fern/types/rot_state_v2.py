

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .rot_slot import RotSlot


class RotStateV2(UniversalBaseModel):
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
