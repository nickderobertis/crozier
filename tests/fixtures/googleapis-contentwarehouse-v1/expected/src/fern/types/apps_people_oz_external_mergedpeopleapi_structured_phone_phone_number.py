

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_structured_phone_phone_number_i18n_data import (
    AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NData,
)


class AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumber(UniversalBaseModel):
    e164: typing.Optional[str] = None
    i18n_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NData],
        FieldMetadata(alias="i18nData"),
        pydantic.Field(alias="i18nData"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
