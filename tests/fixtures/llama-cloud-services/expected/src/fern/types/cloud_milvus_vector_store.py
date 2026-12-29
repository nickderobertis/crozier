

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class CloudMilvusVectorStore(UniversalBaseModel):
    """
    Cloud Milvus Vector Store.
    """

    supports_nested_metadata_filters: typing.Optional[bool] = None
    uri: str
    collection_name: typing.Optional[str] = None
    token: typing.Optional[str] = None
    embedding_dimension: typing.Optional[int] = None
    class_name: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
