

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .master_profile_content_links_display_mode import MasterProfileContentLinksDisplayMode
from .master_profile_link import MasterProfileLink


class MasterProfileContentLinks(UniversalBaseModel):
    display_mode: typing_extensions.Annotated[
        typing.Optional[MasterProfileContentLinksDisplayMode],
        FieldMetadata(alias="displayMode"),
        pydantic.Field(alias="displayMode"),
    ] = None
    items: typing.Optional[typing.List[MasterProfileLink]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
