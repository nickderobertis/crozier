

import datetime as dt
import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2
from ...core.serialization import FieldMetadata
from ...types.meta import Meta


class GetStatementsByAccountIdResponseMeta(Meta):
    first_available_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="firstAvailableDateTime"),
        pydantic.Field(
            alias="firstAvailableDateTime",
            description="The first date and time for which statement data is available for the account",
        ),
    ] = None
    """
    The first date and time for which statement data is available for the account
    """

    last_available_date_time: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastAvailableDateTime"),
        pydantic.Field(
            alias="lastAvailableDateTime",
            description="The last date and time for which statement data is available for the account",
        ),
    ] = None
    """
    The last date and time for which statement data is available for the account
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
