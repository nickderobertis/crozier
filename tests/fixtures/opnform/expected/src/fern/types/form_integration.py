

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .form_integration_status import FormIntegrationStatus


class FormIntegration(UniversalBaseModel):
    id: typing.Optional[float] = pydantic.Field(default=None)
    """
    Unique identifier for the integration.
    """

    form_id: typing.Optional[float] = pydantic.Field(default=None)
    """
    The ID of the associated form.
    """

    integration_id: typing.Optional[str] = pydantic.Field(default=None)
    """
    Type of integration exposed via API, including "webhook" and the provider-specific "make" integration.
    """

    status: typing.Optional[FormIntegrationStatus] = pydantic.Field(default=None)
    """
    Whether the integration is active.
    """

    data: typing.Optional[typing.Dict[str, typing.Any]] = pydantic.Field(default=None)
    """
    Integration-specific configuration. For webhooks, contains webhook_url.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
