

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_about_content_type import (
    AppsPeopleOzExternalMergedpeopleapiAboutContentType,
)
from .apps_people_oz_external_mergedpeopleapi_person_field_metadata import (
    AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata,
)
from .webutil_html_types_safe_html_proto import WebutilHtmlTypesSafeHtmlProto


class AppsPeopleOzExternalMergedpeopleapiAbout(UniversalBaseModel):
    content_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiAboutContentType],
        FieldMetadata(alias="contentType"),
        pydantic.Field(alias="contentType"),
    ] = None
    metadata: typing.Optional[AppsPeopleOzExternalMergedpeopleapiPersonFieldMetadata] = None
    safe_html_value: typing_extensions.Annotated[
        typing.Optional[WebutilHtmlTypesSafeHtmlProto],
        FieldMetadata(alias="safeHtmlValue"),
        pydantic.Field(
            alias="safeHtmlValue",
            description="Sanitized HTML value that is only populated when the SANITIZE_ABOUT_HTML extension is requested.",
        ),
    ] = None
    """
    Sanitized HTML value that is only populated when the SANITIZE_ABOUT_HTML extension is requested.
    """

    value: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
