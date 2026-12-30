

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_structured_phone_phone_number_i18n_data_validation_result import (
    AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult,
)


class AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NData(UniversalBaseModel):
    country_code: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="countryCode"), pydantic.Field(alias="countryCode")
    ] = None
    international_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="internationalNumber"), pydantic.Field(alias="internationalNumber")
    ] = None
    is_valid: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="isValid"), pydantic.Field(alias="isValid")
    ] = None
    national_number: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="nationalNumber"), pydantic.Field(alias="nationalNumber")
    ] = None
    region_code: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="regionCode"), pydantic.Field(alias="regionCode")
    ] = None
    validation_result: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiStructuredPhonePhoneNumberI18NDataValidationResult],
        FieldMetadata(alias="validationResult"),
        pydantic.Field(alias="validationResult"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
