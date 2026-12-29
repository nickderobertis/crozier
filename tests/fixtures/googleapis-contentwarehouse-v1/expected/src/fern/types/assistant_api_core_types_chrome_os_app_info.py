

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesChromeOsAppInfo(UniversalBaseModel):
    """
    The ChromeOS app information of the provider. Next ID: 3
    """

    localized_app_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="localizedAppName"),
        pydantic.Field(alias="localizedAppName", description="The localized app name."),
    ] = None
    """
    The localized app name.
    """

    package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="packageName"),
        pydantic.Field(
            alias="packageName", description="Unique package name that identifies a ChromeOS app of the provider."
        ),
    ] = None
    """
    Unique package name that identifies a ChromeOS app of the provider.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
