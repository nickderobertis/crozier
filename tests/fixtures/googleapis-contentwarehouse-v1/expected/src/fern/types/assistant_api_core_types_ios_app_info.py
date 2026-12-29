

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AssistantApiCoreTypesIosAppInfo(UniversalBaseModel):
    """
    The iOS app information of the provider. Next ID: 4
    """

    bundle_identifier: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bundleIdentifier"),
        pydantic.Field(
            alias="bundleIdentifier", description="Bundle identifier that identifies an iOS app of the provider."
        ),
    ] = None
    """
    Bundle identifier that identifies an iOS app of the provider.
    """

    localized_app_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="localizedAppName"),
        pydantic.Field(alias="localizedAppName", description="The localized app name."),
    ] = None
    """
    The localized app name.
    """

    open_app_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="openAppUrl"),
        pydantic.Field(alias="openAppUrl", description="A URL to open the provider's app."),
    ] = None
    """
    A URL to open the provider's app.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
