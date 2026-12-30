

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .execution_response_elements_item import ExecutionResponseElementsItem


class ExecutionResponse(UniversalBaseModel):
    account_uid: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="accountUid"),
        pydantic.Field(alias="accountUid", description="The unique identifier of the account."),
    ]
    """
    The unique identifier of the account.
    """

    len: int = pydantic.Field()
    """
    The number of elements to return in the response.
    """

    server_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="serverTime"),
        pydantic.Field(alias="serverTime", description="The server time in Coordinated Universal Time (UTC)."),
    ] = None
    """
    The server time in Coordinated Universal Time (UTC).
    """

    elements: typing.List[ExecutionResponseElementsItem] = pydantic.Field()
    """
    The list of event elements.
    """

    continuation_token: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="continuationToken"),
        pydantic.Field(
            alias="continuationToken",
            description="Opaque token to pass to the next request to continue listing events. The `sort` parameter must be the same as in the previous request to continue listing in the same direction.",
        ),
    ] = None
    """
    Opaque token to pass to the next request to continue listing events. The `sort` parameter must be the same as in the previous request to continue listing in the same direction.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
