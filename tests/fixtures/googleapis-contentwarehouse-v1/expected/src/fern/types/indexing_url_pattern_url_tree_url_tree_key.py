

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .indexing_url_pattern_url_tree_url_tree_key_crawler_id import IndexingUrlPatternUrlTreeUrlTreeKeyCrawlerId


class IndexingUrlPatternUrlTreeUrlTreeKey(UniversalBaseModel):
    """
    A UID of URL Tree. There is a hash function and a equality function for UrlTreeKey in //indexing/url_pattern/url_tree/util/url-tree-key-util.h. When adding or deprecating a field in this proto, please also update the hash function and the equality function. LINT.IfChange
    """

    crawler_id: typing_extensions.Annotated[
        typing.Optional[IndexingUrlPatternUrlTreeUrlTreeKeyCrawlerId],
        FieldMetadata(alias="crawlerId"),
        pydantic.Field(alias="crawlerId"),
    ] = None
    domain: typing.Optional[str] = None
    hostname: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
