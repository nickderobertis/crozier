

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BookSourceSummary(UniversalBaseModel):
    source_id: typing_extensions.Annotated[str, FieldMetadata(alias="sourceId"), pydantic.Field(alias="sourceId")]
    book_source_url: typing_extensions.Annotated[
        str, FieldMetadata(alias="bookSourceUrl"), pydantic.Field(alias="bookSourceUrl")
    ]
    book_source_name: typing_extensions.Annotated[
        str, FieldMetadata(alias="bookSourceName"), pydantic.Field(alias="bookSourceName")
    ]
    book_source_group: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="bookSourceGroup"), pydantic.Field(alias="bookSourceGroup")
    ] = None
    book_source_type: typing_extensions.Annotated[
        int, FieldMetadata(alias="bookSourceType"), pydantic.Field(alias="bookSourceType")
    ]
    custom_order: typing_extensions.Annotated[
        int, FieldMetadata(alias="customOrder"), pydantic.Field(alias="customOrder")
    ]
    enabled: bool
    enabled_explore: typing_extensions.Annotated[
        bool, FieldMetadata(alias="enabledExplore"), pydantic.Field(alias="enabledExplore")
    ]
    respond_time: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="respondTime"), pydantic.Field(alias="respondTime")
    ] = None
    weight: typing.Optional[int] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
