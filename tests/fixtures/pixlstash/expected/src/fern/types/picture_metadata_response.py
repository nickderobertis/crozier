

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class PictureMetadataResponse(UniversalBaseModel):
    """
    Serialized picture metadata as returned by search/CRUD endpoints.

    The full picture model is large and dynamic; common fields are enumerated
    here for documentation and ``extra="allow"`` preserves every other field
    (including the search-only ``likeness_score`` overlay).
    """

    id: typing.Optional[int] = None
    format: typing.Optional[str] = None
    score: typing.Optional[int] = None
    likeness_score: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
