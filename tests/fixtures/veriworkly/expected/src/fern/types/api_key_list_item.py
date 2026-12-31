

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ApiKeyListItem(UniversalBaseModel):
    """
    The trimmed shape returned by `GET /api-keys`. The secret is **not** included in any form —
    not even masked. Use `keyPrefix` to identify a key in a list.
    """

    id: str
    name: str
    key_prefix: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="keyPrefix"),
        pydantic.Field(alias="keyPrefix", description="First 8 characters of the key (`vw_` plus 5 hex characters)."),
    ]
    """
    First 8 characters of the key (`vw_` plus 5 hex characters).
    """

    is_active: typing_extensions.Annotated[bool, FieldMetadata(alias="isActive"), pydantic.Field(alias="isActive")]
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    last_used: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastUsed"),
        pydantic.Field(
            alias="lastUsed",
            description="Written at most once every 5 minutes per key, so it lags real usage slightly.",
        ),
    ] = None
    """
    Written at most once every 5 minutes per key, so it lags real usage slightly.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
