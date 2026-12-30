

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantGroundingRankerDeviceTargetingLabels(UniversalBaseModel):
    """
    Labels tagged by Device Targeting library (Lumos). See go/hgr-lumos-integration and go/lumos-feature-extraction for more details. Next ID: 2
    """

    is_selected_by_lumos: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isSelectedByLumos"),
        pydantic.Field(
            alias="isSelectedByLumos",
            description="Indicate whether the device is selected by Lumos as the target device.",
        ),
    ] = None
    """
    Indicate whether the device is selected by Lumos as the target device.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
