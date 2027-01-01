

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .webhooks_migrated_flow import WebhooksMigratedFlow


class Webhooks(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    The index of the webhook.
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the webhook.
    """

    method: typing.Optional[str] = pydantic.Field(default=None)
    """
    Method used in the webhook.
    """

    url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the webhook.
    """

    status: typing.Optional[str] = pydantic.Field(default=None)
    """
    The status of the webhook.
    """

    data: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If yes, send the content of what was done
    """

    actions: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    The actions that triggers this webhook.
    """

    collections: typing.Optional[typing.List[str]] = None
    headers: typing.Optional[typing.Any] = None
    was_active_before_deprecation: typing.Optional[bool] = None
    migrated_flow: typing.Optional[WebhooksMigratedFlow] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Webhooks)
