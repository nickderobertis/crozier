

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .get_paste_model import GetPasteModel


class PastesListResponse(UniversalBaseModel):
    pastes: typing.List[GetPasteModel]
    has_more: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="hasMore"),
        pydantic.Field(
            alias="hasMore",
            description="Indicates whether there are more pastes to load after the ones included in this response",
        ),
    ]
    """
    Indicates whether there are more pastes to load after the ones included in this response
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
