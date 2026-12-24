

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ToolboxItemDebugInfo(UniversalBaseModel):
    """
    debug
    """

    snd_infra_algorithm_name: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="SND_INFRA_ALGORITHM_NAME"),
        pydantic.Field(alias="SND_INFRA_ALGORITHM_NAME"),
    ] = None
    snd_infra_blenders: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="SND_INFRA_BLENDERS"),
        pydantic.Field(alias="SND_INFRA_BLENDERS"),
    ] = None
    elastic_search_explanations: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="ELASTIC_SEARCH_EXPLANATIONS"),
        pydantic.Field(alias="ELASTIC_SEARCH_EXPLANATIONS"),
    ] = None
    elastic_search_documents: typing_extensions.Annotated[
        typing.Optional[typing.Any],
        FieldMetadata(alias="ELASTIC_SEARCH_DOCUMENTS"),
        pydantic.Field(alias="ELASTIC_SEARCH_DOCUMENTS"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
