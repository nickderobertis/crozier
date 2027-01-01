

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .connection import Connection


class ConnectionsPage(UniversalBaseModel):
    contents: typing.Optional[typing.List[Connection]] = pydantic.Field(default=None)
    """
    
    """

    kind: str = pydantic.Field()
    """
    
    """

    self_: typing_extensions.Annotated[str, FieldMetadata(alias="self"), pydantic.Field(alias="self", description="")]
    """
    
    """

    page_of: typing_extensions.Annotated[
        str, FieldMetadata(alias="pageOf"), pydantic.Field(alias="pageOf", description="")
    ]
    """
    
    """

    next: typing.Optional[str] = pydantic.Field(default=None)
    """
    
    """

    previous: typing.Optional[str] = pydantic.Field(default=None)
    """
    
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
