

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class PutApiV2RobotCapabilitiesWifiConfigurationCapabilityRequestCredentials(UniversalBaseModel):
    type: typing.Optional[str] = None
    type_specific_settings: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Any]],
        FieldMetadata(alias="typeSpecificSettings"),
        pydantic.Field(
            alias="typeSpecificSettings", description="Settings depending on type, for example WPA preshared key"
        ),
    ] = None
    """
    Settings depending on type, for example WPA preshared key
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
