

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .interaction_mode import InteractionMode


class PreparationControls(UniversalBaseModel):
    confirm_bdmv_rescan: typing_extensions.Annotated[
        bool, FieldMetadata(alias="ConfirmBDMVRescan"), pydantic.Field(alias="ConfirmBDMVRescan")
    ]
    force_recheck: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="ForceRecheck"), pydantic.Field(alias="ForceRecheck")
    ] = None
    interaction: typing_extensions.Annotated[
        InteractionMode, FieldMetadata(alias="Interaction"), pydantic.Field(alias="Interaction")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
