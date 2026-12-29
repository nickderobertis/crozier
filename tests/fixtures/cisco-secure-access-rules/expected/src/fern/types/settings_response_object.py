

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .setting_name import SettingName
from .setting_value import SettingValue


class SettingsResponseObject(UniversalBaseModel):
    """
    The properties of the rule setting.
    """

    setting_name: typing_extensions.Annotated[
        SettingName, FieldMetadata(alias="settingName"), pydantic.Field(alias="settingName")
    ]
    setting_value: typing_extensions.Annotated[
        SettingValue, FieldMetadata(alias="settingValue"), pydantic.Field(alias="settingValue")
    ]
    created_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date and time that the rule setting was created."),
    ] = None
    """
    The date and time that the rule setting was created.
    """

    modified_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modifiedAt"),
        pydantic.Field(alias="modifiedAt", description="The date and time that the rule setting was modified."),
    ] = None
    """
    The date and time that the rule setting was modified.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
