

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ShareProperties(UniversalBaseModel):
    """
    Describes a share.
    """

    name: typing.Optional[str] = None
    validity: int
    description: typing.Optional[str] = None
    max_views: typing_extensions.Annotated[int, FieldMetadata(alias="maxViews"), pydantic.Field(alias="maxViews")]
    password: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
