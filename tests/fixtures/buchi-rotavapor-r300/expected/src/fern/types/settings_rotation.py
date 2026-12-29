

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SettingsRotation(UniversalBaseModel):
    """
    Rotation related settings.
    """

    start_rotation_on_start: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="startRotationOnStart"),
        pydantic.Field(
            alias="startRotationOnStart", description="Evaporating flask starts rotating when distillation is started."
        ),
    ] = None
    """
    Evaporating flask starts rotating when distillation is started.
    """

    stop_rotation_on_finish: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="stopRotationOnFinish"),
        pydantic.Field(
            alias="stopRotationOnFinish",
            description="Evaporating flask stops rotating after automatic or manual termination of distillation.",
        ),
    ] = None
    """
    Evaporating flask stops rotating after automatic or manual termination of distillation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
