

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SettingsCooling(UniversalBaseModel):
    """
    Cooling related settings.
    """

    stop_cooling_on_finish: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="stopCoolingOnFinish"),
        pydantic.Field(
            alias="stopCoolingOnFinish",
            description="The Recirculating Chiller automatically switches off after automatic or manual termination of distillation.",
        ),
    ] = None
    """
    The Recirculating Chiller automatically switches off after automatic or manual termination of distillation.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
