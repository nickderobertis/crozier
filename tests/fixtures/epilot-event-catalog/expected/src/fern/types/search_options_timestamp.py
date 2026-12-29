

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class SearchOptionsTimestamp(UniversalBaseModel):
    """
    Filter events by timestamp range
    """

    from_: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="from"),
        pydantic.Field(alias="from", description="Start timestamp in ISO 8601 format"),
    ] = None
    """
    Start timestamp in ISO 8601 format
    """

    to: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    End timestamp in ISO 8601 format
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
