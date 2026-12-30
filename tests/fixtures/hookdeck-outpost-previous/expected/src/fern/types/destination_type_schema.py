

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .destination_schema_field import DestinationSchemaField
from .destination_type_schema_setup_link import DestinationTypeSchemaSetupLink


class DestinationTypeSchema(UniversalBaseModel):
    type: typing.Optional[str] = None
    label: typing.Optional[str] = None
    description: typing.Optional[str] = None
    icon: typing.Optional[str] = pydantic.Field(default=None)
    """
    SVG icon string.
    """

    instructions: typing.Optional[str] = pydantic.Field(default=None)
    """
    Markdown instructions.
    """

    setup_link: typing.Optional[DestinationTypeSchemaSetupLink] = pydantic.Field(default=None)
    """
    Some destinations may have an OAuth flow or other managed-setup flow that can be triggered with a link. If a `setup_link` is set then the user should be prompted to follow the link to configure the destination.
    See the [building your own UI guide](https://outpost.hookdeck.com/guides/building-your-own-ui.mdx) for recommended UI patterns and wireframes for implementation in your own app.
    """

    config_fields: typing.Optional[typing.List[DestinationSchemaField]] = pydantic.Field(default=None)
    """
    Config fields are non-secret values that can be stored and displayed to the user in plain text.
    """

    credential_fields: typing.Optional[typing.List[DestinationSchemaField]] = pydantic.Field(default=None)
    """
    Credential fields are secret values that will be AES encrypted and obfuscated to the user. Some credentials may not be obfuscated; the destination type dictates the obfuscation logic.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
