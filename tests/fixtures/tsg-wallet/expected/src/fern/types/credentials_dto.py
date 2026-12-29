

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .credential import Credential
from .data_integrity_proof import DataIntegrityProof


class CredentialsDto(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Unique identifier of the credential record
    """

    target_did: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="targetDid"),
        pydantic.Field(alias="targetDid", description="Target decentralized identifier"),
    ]
    """
    Target decentralized identifier
    """

    credential: Credential = pydantic.Field()
    """
    The verifiable credential object
    """

    proof: typing.List[DataIntegrityProof]
    jwt: typing.Optional[str] = pydantic.Field(default=None)
    """
    JWT representation of the credential
    """

    self_issued: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="selfIssued"),
        pydantic.Field(alias="selfIssued", description="If the credential is self issued"),
    ]
    """
    If the credential is self issued
    """

    revoked: bool = pydantic.Field()
    """
    Indicates if the credential has been revoked
    """

    status_list_index: typing_extensions.Annotated[
        typing.Optional[float],
        FieldMetadata(alias="statusListIndex"),
        pydantic.Field(alias="statusListIndex", description="Optional status list index"),
    ] = None
    """
    Optional status list index
    """

    created_date: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="createdDate"),
        pydantic.Field(alias="createdDate", description="Creation timestamp"),
    ]
    """
    Creation timestamp
    """

    modified_date: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="modifiedDate"),
        pydantic.Field(alias="modifiedDate", description="Modification timestamp"),
    ]
    """
    Modification timestamp
    """

    deleted_date: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedDate"),
        pydantic.Field(alias="deletedDate", description="Optional deletion timestamp"),
    ] = None
    """
    Optional deletion timestamp
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
