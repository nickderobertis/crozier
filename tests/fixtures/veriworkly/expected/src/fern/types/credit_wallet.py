

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class CreditWallet(UniversalBaseModel):
    balance: typing.Optional[int] = None
    reserved: typing.Optional[int] = pydantic.Field(default=None)
    """
    Credits currently held by in-flight AI generations that have not yet committed or been released.
    """

    lifetime_credited: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lifetimeCredited"), pydantic.Field(alias="lifetimeCredited")
    ] = None
    lifetime_debited: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="lifetimeDebited"), pydantic.Field(alias="lifetimeDebited")
    ] = None
    next_expiry_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="nextExpiryAt"), pydantic.Field(alias="nextExpiryAt")
    ] = None
    next_expiry_credits: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="nextExpiryCredits"), pydantic.Field(alias="nextExpiryCredits")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
