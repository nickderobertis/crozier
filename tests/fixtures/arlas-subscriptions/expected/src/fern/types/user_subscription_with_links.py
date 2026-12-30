

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .link import Link
from .subscription import Subscription


class UserSubscriptionWithLinks(UniversalBaseModel):
    id: typing.Optional[str] = None
    created_at: typing.Optional[int] = None
    modified_at: typing.Optional[int] = None
    created_by_admin: typing.Optional[bool] = None
    deleted: typing.Optional[bool] = None
    created_by: str
    active: bool
    starts_at: int
    expires_at: int
    title: str
    subscription: Subscription
    user_metadatas: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, typing.Dict[str, typing.Any]]],
        FieldMetadata(alias="userMetadatas"),
        pydantic.Field(alias="userMetadatas"),
    ] = None
    links: typing_extensions.Annotated[
        typing.Optional[typing.Dict[str, Link]], FieldMetadata(alias="_links"), pydantic.Field(alias="_links")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
