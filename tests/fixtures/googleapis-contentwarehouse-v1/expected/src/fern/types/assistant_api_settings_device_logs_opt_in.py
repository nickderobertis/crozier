

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiSettingsDeviceLogsOptIn(UniversalBaseModel):
    opt_in_enabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="optInEnabled"),
        pydantic.Field(
            alias="optInEnabled",
            description="Indicates whether the crash logs can be uploaded and the device logs can be enabled",
        ),
    ] = None
    """
    Indicates whether the crash logs can be uploaded and the device logs can be enabled
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
