

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SettingsLift(UniversalBaseModel):
    """
    Lift related settings.
    """

    depth_stop: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="depthStop"),
        pydantic.Field(alias="depthStop", description="Depth stop limit in millimeters."),
    ] = None
    """
    Depth stop limit in millimeters.
    """

    immerse_on_start: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="immerseOnStart"),
        pydantic.Field(
            alias="immerseOnStart",
            description="Evaporating flask is automatically immersed in the heating bath when distillation is started.",
        ),
    ] = None
    """
    Evaporating flask is automatically immersed in the heating bath when distillation is started.
    """

    lift_out_flask_on_finish: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="liftOutFlaskOnFinish"),
        pydantic.Field(
            alias="liftOutFlaskOnFinish",
            description="Evaporating flask is automatically lifted out of the heating bath after automatic or manual termination of distillation.",
        ),
    ] = None
    """
    Evaporating flask is automatically lifted out of the heating bath after automatic or manual termination of distillation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
