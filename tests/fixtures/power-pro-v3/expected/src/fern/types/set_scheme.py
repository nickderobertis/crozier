

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .ramp_set_scheme_sets_item import RampSetSchemeSetsItem


class SetScheme_Fixed(UniversalBaseModel):
    """
    Set scheme for generating sets. Supports FIXED and RAMP types.
    """

    type: typing.Literal["FIXED"] = "FIXED"
    sets: typing.Optional[int] = None
    reps: typing.Optional[int] = None
    is_amrap: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isAmrap"), pydantic.Field(alias="isAmrap")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


class SetScheme_Ramp(UniversalBaseModel):
    """
    Set scheme for generating sets. Supports FIXED and RAMP types.
    """

    type: typing.Literal["RAMP"] = "RAMP"
    sets: typing.Optional[typing.List[RampSetSchemeSetsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


SetScheme = typing_extensions.Annotated[
    typing.Union[SetScheme_Fixed, SetScheme_Ramp], pydantic.Field(discriminator="type")
]
