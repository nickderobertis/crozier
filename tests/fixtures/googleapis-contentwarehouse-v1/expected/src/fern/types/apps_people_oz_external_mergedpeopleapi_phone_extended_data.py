

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_structured_phone import AppsPeopleOzExternalMergedpeopleapiStructuredPhone


class AppsPeopleOzExternalMergedpeopleapiPhoneExtendedData(UniversalBaseModel):
    structured_phone: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiStructuredPhone],
        FieldMetadata(alias="structuredPhone"),
        pydantic.Field(alias="structuredPhone", description="For use with Hangouts extension."),
    ] = None
    """
    For use with Hangouts extension.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
