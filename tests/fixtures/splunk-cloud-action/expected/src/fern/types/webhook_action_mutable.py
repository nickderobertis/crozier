

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class WebhookActionMutable(UniversalBaseModel):
    title: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable title for the action. Must be less than 128 characters.
    """

    webhook_headers: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.List[str]]],
        FieldMetadata(alias="webhookHeaders"),
        pydantic.Field(alias="webhookHeaders"),
    ] = None
    webhook_payload: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webhookPayload"),
        pydantic.Field(
            alias="webhookPayload",
            description="The (possibly) templated payload body, which is POSTed to the webhookUrl when invoked.",
        ),
    ] = None
    """
    The (possibly) templated payload body, which is POSTed to the webhookUrl when invoked.
    """

    webhook_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="webhookUrl"),
        pydantic.Field(alias="webhookUrl", description="Only HTTPS is allowed."),
    ] = None
    """
    Only HTTPS is allowed.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
