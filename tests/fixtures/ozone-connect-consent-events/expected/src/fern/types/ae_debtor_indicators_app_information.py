

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class AeDebtorIndicatorsAppInformation(UniversalBaseModel):
    """
    Mobile application specific information
    """

    app_version: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="AppVersion"),
        pydantic.Field(alias="AppVersion", description="Version of the mobile application"),
    ] = None
    """
    Version of the mobile application
    """

    package_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="PackageName"),
        pydantic.Field(alias="PackageName", description="Application package identifier"),
    ] = None
    """
    Application package identifier
    """

    build_number: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="BuildNumber"),
        pydantic.Field(alias="BuildNumber", description="Application build number"),
    ] = None
    """
    Application build number
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
