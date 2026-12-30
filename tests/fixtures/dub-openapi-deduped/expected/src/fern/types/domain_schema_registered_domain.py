

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DomainSchemaRegisteredDomain(UniversalBaseModel):
    """
    The registered domain record.
    """

    id: str = pydantic.Field()
    """
    The ID of the registered domain record.
    """

    created_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="The date the domain was created."),
    ]
    """
    The date the domain was created.
    """

    expires_at: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="expiresAt"),
        pydantic.Field(alias="expiresAt", description="The date the domain expires."),
    ]
    """
    The date the domain expires.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
