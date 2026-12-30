

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .domain_schema_registered_domain import DomainSchemaRegisteredDomain


class DomainSchema(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    The unique identifier of the domain.
    """

    slug: str = pydantic.Field()
    """
    The domain name.
    """

    verified: bool = pydantic.Field()
    """
    Whether the domain is verified.
    """

    primary: bool = pydantic.Field()
    """
    Whether the domain is the primary domain for the workspace.
    """

    archived: bool = pydantic.Field()
    """
    Whether the domain is archived.
    """

    placeholder: typing.Optional[str] = pydantic.Field(default=None)
    """
    Provide context to your teammates in the link creation modal by showing them an example of a link to be shortened.
    """

    expired_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="expiredUrl"),
        pydantic.Field(
            alias="expiredUrl", description="The URL to redirect to when a link under this domain has expired."
        ),
    ] = None
    """
    The URL to redirect to when a link under this domain has expired.
    """

    not_found_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="notFoundUrl"),
        pydantic.Field(
            alias="notFoundUrl", description="The URL to redirect to when a link under this domain doesn't exist."
        ),
    ] = None
    """
    The URL to redirect to when a link under this domain doesn't exist.
    """

    logo: typing.Optional[str] = pydantic.Field(default=None)
    """
    The logo of the domain.
    """

    created_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date the domain was created."),
    ]
    """
    The date the domain was created.
    """

    updated_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="The date the domain was last updated."),
    ]
    """
    The date the domain was last updated.
    """

    registered_domain: typing_extensions.Annotated[
        typing.Optional[DomainSchemaRegisteredDomain],
        FieldMetadata(alias="registeredDomain"),
        pydantic.Field(alias="registeredDomain", description="The registered domain record."),
    ] = None
    """
    The registered domain record.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
