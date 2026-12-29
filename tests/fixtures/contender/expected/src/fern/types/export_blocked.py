

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ExportBlocked(UniversalBaseModel):
    """
    409 body when export is gated: the bullets still awaiting sign-off (invariant 2).
    """

    blocked_bullet_ids: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="blockedBulletIds"), pydantic.Field(alias="blockedBulletIds")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
