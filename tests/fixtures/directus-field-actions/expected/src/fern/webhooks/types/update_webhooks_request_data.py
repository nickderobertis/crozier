

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata


class UpdateWebhooksRequestData(UniversalBaseModel):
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

    actions: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    The actions that triggers this webhook.
    """

    system_collections: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="system-collections"),
        pydantic.Field(alias="system-collections", description="The collections that triggers this webhook."),
    ] = None
    """
    The collections that triggers this webhook.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
