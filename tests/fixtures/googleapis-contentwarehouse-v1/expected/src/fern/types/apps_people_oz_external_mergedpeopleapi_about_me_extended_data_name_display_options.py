

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_about_me_extended_data_name_display_options_nickname_option import (
    AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataNameDisplayOptionsNicknameOption,
)


class AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataNameDisplayOptions(UniversalBaseModel):
    """
    See NameDisplayOptions in //depot/google3/focus/backend/proto/backend.proto. See also go/nickname-mess.
    """

    nickname_option: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAboutMeExtendedDataNameDisplayOptionsNicknameOption],
        FieldMetadata(alias="nicknameOption"),
        pydantic.Field(alias="nicknameOption"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
