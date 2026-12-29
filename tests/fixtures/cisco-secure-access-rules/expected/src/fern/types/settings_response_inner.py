

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .setting_name import SettingName
from .setting_value import SettingValue


class SettingsResponseInner(UniversalBaseModel):
    setting_name: typing_extensions.Annotated[
        SettingName, FieldMetadata(alias="settingName"), pydantic.Field(alias="settingName")
    ]
    setting_value: typing_extensions.Annotated[
        SettingValue, FieldMetadata(alias="settingValue"), pydantic.Field(alias="settingValue")
    ]
    created_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date and time that the rule was created."),
    ] = None
    """
    The date and time that the rule was created.
    """

    modified_at: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="modifiedAt"),
        pydantic.Field(alias="modifiedAt", description="The date and time that the rule was modified."),
    ] = None
    """
    The date and time that the rule was modified.
    """

    setting_id: typing_extensions.Annotated[int, FieldMetadata(alias="settingId"), pydantic.Field(alias="settingId")]
    is_global: typing_extensions.Annotated[bool, FieldMetadata(alias="isGlobal"), pydantic.Field(alias="isGlobal")]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
