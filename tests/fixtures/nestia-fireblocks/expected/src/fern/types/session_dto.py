

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .session_dto_connection_method import SessionDtoConnectionMethod
from .session_dto_connection_type import SessionDtoConnectionType
from .session_dto_fee_level import SessionDtoFeeLevel
from .session_metadata import SessionMetadata


class SessionDto(UniversalBaseModel):
    id: str = pydantic.Field()
    """
    Id of the connection
    """

    user_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="userId"),
        pydantic.Field(alias="userId", description="Id of the user that created the connection"),
    ]
    """
    Id of the user that created the connection
    """

    session_metadata: typing_extensions.Annotated[
        SessionMetadata,
        FieldMetadata(alias="sessionMetadata"),
        pydantic.Field(alias="sessionMetadata", description="Metadata of the connection (provided by the dapp)"),
    ]
    """
    Metadata of the connection (provided by the dapp)
    """

    vault_account_id: typing_extensions.Annotated[
        float,
        FieldMetadata(alias="vaultAccountId"),
        pydantic.Field(alias="vaultAccountId", description="The vault to connect"),
    ]
    """
    The vault to connect
    """

    fee_level: typing_extensions.Annotated[
        SessionDtoFeeLevel,
        FieldMetadata(alias="feeLevel"),
        pydantic.Field(alias="feeLevel", description="The default fee level"),
    ]
    """
    The default fee level
    """

    chain_ids: typing_extensions.Annotated[
        typing.List[str],
        FieldMetadata(alias="chainIds"),
        pydantic.Field(alias="chainIds", description="The chains approved for the connection"),
    ]
    """
    The chains approved for the connection
    """

    connection_type: typing_extensions.Annotated[
        SessionDtoConnectionType,
        FieldMetadata(alias="connectionType"),
        pydantic.Field(alias="connectionType", description="The connection's type"),
    ]
    """
    The connection's type
    """

    connection_method: typing_extensions.Annotated[
        SessionDtoConnectionMethod,
        FieldMetadata(alias="connectionMethod"),
        pydantic.Field(alias="connectionMethod", description="The method through which the connection was established"),
    ]
    """
    The method through which the connection was established
    """

    creation_date: typing_extensions.Annotated[
        dt.datetime,
        FieldMetadata(alias="creationDate"),
        pydantic.Field(alias="creationDate", description="Timestamp of the session's creation"),
    ]
    """
    Timestamp of the session's creation
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
