

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class RepositoryAnnotationsRdfaRdfaRichSnippetsApplicationRank(UniversalBaseModel):
    app_store_link: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="appStoreLink"), pydantic.Field(alias="appStoreLink")
    ] = None
    category_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="categoryId"), pydantic.Field(alias="categoryId")
    ] = None
    category_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="categoryName"), pydantic.Field(alias="categoryName")
    ] = None
    chart_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="chartType"), pydantic.Field(alias="chartType")
    ] = None
    rank: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
