

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .alias_id_name import AliasIdName


class ShareListItem(UniversalBaseModel):
    """
    Some details about a share used when searching for shares.
    """

    id: str
    name: typing.Optional[str] = None
    alias_info: typing_extensions.Annotated[
        typing.Optional[AliasIdName], FieldMetadata(alias="aliasInfo"), pydantic.Field(alias="aliasInfo")
    ] = None
    validity: int
    max_views: typing_extensions.Annotated[int, FieldMetadata(alias="maxViews"), pydantic.Field(alias="maxViews")]
    password: bool
    created: int
    files: int
    size: int
    published: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
