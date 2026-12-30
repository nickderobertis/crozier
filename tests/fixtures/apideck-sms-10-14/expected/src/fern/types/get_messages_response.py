

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .links import Links
from .message import Message
from .meta import Meta
from .raw import Raw


class GetMessagesResponse(UniversalBaseModel):
    status_code: int = pydantic.Field()
    """
    HTTP Response Status Code
    """

    status: str = pydantic.Field()
    """
    HTTP Response Status
    """

    service: str = pydantic.Field()
    """
    Apideck ID of service provider
    """

    resource: str = pydantic.Field()
    """
    Unified API resource name
    """

    operation: str = pydantic.Field()
    """
    Operation performed
    """

    data: typing.List[Message]
    raw: typing_extensions.Annotated[
        typing.Optional[Raw], FieldMetadata(alias="_raw"), pydantic.Field(alias="_raw")
    ] = None
    meta: typing.Optional[Meta] = None
    links: typing.Optional[Links] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
