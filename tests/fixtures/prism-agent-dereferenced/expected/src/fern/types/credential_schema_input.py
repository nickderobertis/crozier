

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CredentialSchemaInput(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    A human-readable name for the credential schema. A piece of Metadata.
    """

    version: str = pydantic.Field()
    """
    Denotes the revision of a given Credential Schema. It should follow semantic version convention to describe the impact of the schema evolution.
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    A human-readable description of the credential schema
    """

    type: str = pydantic.Field()
    """
    This field resolves to a JSON schema with details about the schema metadata that applies to the schema. A piece of Metadata.
    """

    schema_: typing_extensions.Annotated[typing.Any, FieldMetadata(alias="schema"), pydantic.Field(alias="schema")]
    tags: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    Tokens that allow to lookup and filter the credential schema records.
    """

    author: str = pydantic.Field()
    """
    DID of the identity which authored the credential schema. A piece of Metadata.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
