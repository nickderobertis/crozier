

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_settings_webview_filter_state import AssistantApiSettingsWebviewFilterState


class AssistantApiSettingsWebviewFilter(UniversalBaseModel):
    """
    Specification of which webview features can be used.
    """

    jasper_webview_consent: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="jasperWebviewConsent"),
        pydantic.Field(
            alias="jasperWebviewConsent", description="Indicates if user has consented Jasper warning message."
        ),
    ] = None
    """
    Indicates if user has consented Jasper warning message.
    """

    state: typing.Optional[AssistantApiSettingsWebviewFilterState] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
