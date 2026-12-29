

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .managed_account_dto_state import ManagedAccountDtoState


class ManagedAccountDto(UniversalBaseModel):
    """
    ~
    """

    account_holder_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountHolderId"),
        pydantic.Field(alias="accountHolderId", description="~"),
    ] = None
    """
    ~
    """

    credits: typing.Optional[float] = pydantic.Field(default=None)
    """
    ~
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    last_login: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastLogin"),
        pydantic.Field(alias="lastLogin", description="~"),
    ] = None
    """
    ~
    """

    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    ~
    """

    state: typing.Optional[ManagedAccountDtoState] = pydantic.Field(default=None)
    """
    ~
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
