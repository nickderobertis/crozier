

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class DidDocumentMetadata(UniversalBaseModel):
    """
    [DID document metadata](https://www.w3.org/TR/did-core/#did-document-metadata)
    """

    deactivated: typing.Optional[bool] = pydantic.Field(default=None)
    """
    If a DID has been deactivated, DID document metadata MUST include this property with the boolean value true. If a DID has not been deactivated, this property is OPTIONAL, but if included, MUST have the boolean value false.
    """

    canonical_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="canonicalId"),
        pydantic.Field(
            alias="canonicalId",
            description="\nA DID in canonical form.\nIf a DID is in long form and has been published, DID document metadata MUST contain a `canonicalId`` property with the short form DID as its value.\nIf a DID in short form or has not been published, DID document metadata MUST NOT contain a `canonicalId` property.",
        ),
    ] = None
    """
    
    A DID in canonical form.
    If a DID is in long form and has been published, DID document metadata MUST contain a `canonicalId`` property with the short form DID as its value.
    If a DID in short form or has not been published, DID document metadata MUST NOT contain a `canonicalId` property.
    """

    version_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="versionId"),
        pydantic.Field(
            alias="versionId",
            description="\nDID document metadata MUST contain a versionId property with the hash of the AtalaOperation contained in the latest valid SignedAtalaOperation that created the DID or changed the DID's internal state.",
        ),
    ] = None
    """
    
    DID document metadata MUST contain a versionId property with the hash of the AtalaOperation contained in the latest valid SignedAtalaOperation that created the DID or changed the DID's internal state.
    """

    created: typing.Optional[str] = pydantic.Field(default=None)
    """
    The timestamp of the Cardano block that contained the first valid SignedAtalaOperation with a CreateDIDOperation that created the DID.
    """

    updated: typing.Optional[str] = pydantic.Field(default=None)
    """
    The timestamp of the Cardano block that contained the latest valid SignedAtalaOperation that changed the DID's internal state.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
