

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantLogsProviderAnnotationLog(UniversalBaseModel):
    """
    Provider annotation annotated from the query. These fields contain the detailed information for the provider. (e.g. for Youtube, package_names contains "com.google.android.youtube", localized_names contains "youtube", and lang contains "en" from "en-US" which depends on user's setting.)
    """

    lang: typing.Optional[str] = None
    localized_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="localizedNames"), pydantic.Field(alias="localizedNames")
    ] = None
    package_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="packageNames"), pydantic.Field(alias="packageNames")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
