

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class PredicateDataFeed(UniversalBaseModel):
    uuid_: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="uuid"), pydantic.Field(alias="uuid")
    ] = None
    name: typing.Optional[str] = None
    predicate_lang: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="predicateLang"), pydantic.Field(alias="predicateLang")
    ] = None
    data_source_endpoint: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="dataSourceEndpoint"), pydantic.Field(alias="dataSourceEndpoint")
    ] = None
    predicate: typing.Optional[str] = None
    auth_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="authType"), pydantic.Field(alias="authType")
    ] = None
    tags: typing.Optional[typing.List[str]] = None
    archive: typing.Optional[bool] = None
    sync: typing.Optional[bool] = None
    filter_groups: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="filterGroups"), pydantic.Field(alias="filterGroups")
    ] = None
    federated: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
