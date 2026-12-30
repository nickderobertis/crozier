

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .dynamic_retrieval_config import DynamicRetrievalConfig


class GoogleSearchRetrieval(UniversalBaseModel):
    """
    Tool to retrieve public web data for grounding, powered by Google.
    """

    dynamic_retrieval_config: typing_extensions.Annotated[
        typing.Optional[DynamicRetrievalConfig],
        FieldMetadata(alias="dynamicRetrievalConfig"),
        pydantic.Field(
            alias="dynamicRetrievalConfig",
            description="Specifies the dynamic retrieval configuration for the given source.",
        ),
    ] = None
    """
    Specifies the dynamic retrieval configuration for the given source.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
