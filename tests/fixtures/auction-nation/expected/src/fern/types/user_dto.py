

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class UserDto(UniversalBaseModel):
    id: typing.Optional[str] = None
    user_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="userName"), pydantic.Field(alias="userName")
    ] = None
    email: typing.Optional[str] = None
    language_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="languageId"), pydantic.Field(alias="languageId")
    ] = None
    currency_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="currencyId"), pydantic.Field(alias="currencyId")
    ] = None
    time_zone_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="timeZoneId"), pydantic.Field(alias="timeZoneId")
    ] = None
    display_setting_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="displaySettingId"), pydantic.Field(alias="displaySettingId")
    ] = None
    roles: typing.Optional[typing.List[str]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
