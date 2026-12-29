

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .setting_name import SettingName
from .setting_value import SettingValue


class SettingsRequestInner(UniversalBaseModel):
    """
    The name and value of the setting.
    """

    setting_name: typing_extensions.Annotated[
        typing.Optional[SettingName], FieldMetadata(alias="settingName"), pydantic.Field(alias="settingName")
    ] = None
    setting_value: typing_extensions.Annotated[
        typing.Optional[SettingValue], FieldMetadata(alias="settingValue"), pydantic.Field(alias="settingValue")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
