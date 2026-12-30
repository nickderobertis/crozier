

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_converter_robots_info import IndexingConverterRobotsInfo


class CompositeDocRobotsInfoList(UniversalBaseModel):
    """
    List of robots info parsed for the user-agents other than the default used to crawl this page.
    """

    news_robots_info: typing_extensions.Annotated[
        typing.Optional[IndexingConverterRobotsInfo],
        FieldMetadata(alias="newsRobotsInfo"),
        pydantic.Field(alias="newsRobotsInfo"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
