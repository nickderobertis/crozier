

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_app_integrations_settings_handle_requests_with_predicted_apps import (
    AssistantApiAppIntegrationsSettingsHandleRequestsWithPredictedApps,
)


class AssistantApiAppIntegrationsSettings(UniversalBaseModel):
    """
    Contains the app privacy bits used for App Integrations implicit request. (go/app-privacy-settings-for-implicit-requests)
    """

    handle_requests_with_predicted_apps: typing_extensions.Annotated[
        typing.Optional[AssistantApiAppIntegrationsSettingsHandleRequestsWithPredictedApps],
        FieldMetadata(alias="handleRequestsWithPredictedApps"),
        pydantic.Field(
            alias="handleRequestsWithPredictedApps",
            description="Whether to enable Assistant to handle request with predicted apps.",
        ),
    ] = None
    """
    Whether to enable Assistant to handle request with predicted apps.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
