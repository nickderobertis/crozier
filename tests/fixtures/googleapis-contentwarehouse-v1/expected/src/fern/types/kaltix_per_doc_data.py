

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class KaltixPerDocData(UniversalBaseModel):
    kaltix_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="KaltixRank"),
        pydantic.Field(alias="KaltixRank", description="approx. 2 bytes for top 1B"),
    ] = None
    """
    approx. 2 bytes for top 1B
    """

    local_kaltix_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="LocalKaltixRank"),
        pydantic.Field(alias="LocalKaltixRank", description="empty for now"),
    ] = None
    """
    empty for now
    """

    site_kaltix_rank: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="SiteKaltixRank"),
        pydantic.Field(alias="SiteKaltixRank", description="empty for now"),
    ] = None
    """
    empty for now
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
