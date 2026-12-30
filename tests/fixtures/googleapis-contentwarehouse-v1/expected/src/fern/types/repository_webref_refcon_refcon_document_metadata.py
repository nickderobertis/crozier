

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .repository_webref_refcon_query_stats import RepositoryWebrefRefconQueryStats


class RepositoryWebrefRefconRefconDocumentMetadata(UniversalBaseModel):
    """
    Encapsulates additional CDoc metadata needed by Refcon.
    """

    query_stats: typing_extensions.Annotated[
        typing.Optional[RepositoryWebrefRefconQueryStats],
        FieldMetadata(alias="queryStats"),
        pydantic.Field(alias="queryStats"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
