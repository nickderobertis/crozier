

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NlpSciencelitArticleId(UniversalBaseModel):
    """
    Article IDs associated with an article (e.g., PMID, DOI, PMC).
    """

    id: typing.Optional[str] = None
    id_type: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="idType"), pydantic.Field(alias="idType")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
