

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_reauth_trusted_device_settings_trust_settings import (
    AssistantApiSettingsReauthTrustedDeviceSettingsTrustSettings,
)


class AssistantApiSettingsReauthTrustedDeviceSettings(UniversalBaseModel):
    """
    Settings related to Assistant reauth. go/assistant-reauth-verify-skip Next id: 2
    """

    trust_settings_for_client: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, AssistantApiSettingsReauthTrustedDeviceSettingsTrustSettings]],
        FieldMetadata(alias="trustSettingsForClient"),
        pydantic.Field(
            alias="trustSettingsForClient",
            description="Mapping from integrator client id to device's trust settings. Id from assistant/agent_platform/transactions/reauth/reauth_client.proto.",
        ),
    ] = None
    """
    Mapping from integrator client id to device's trust settings. Id from assistant/agent_platform/transactions/reauth/reauth_client.proto.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
