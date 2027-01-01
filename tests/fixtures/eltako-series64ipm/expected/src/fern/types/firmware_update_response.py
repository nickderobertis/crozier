

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .update_data_object import UpdateDataObject


class FirmwareUpdateResponse(UniversalBaseModel):
    """
    Firmware update response
    """

    data: UpdateDataObject
    headers: typing.List[str] = pydantic.Field()
    """
    Contains headers that need to be set when communicating with an update server. The "Transfer-Encoding: chunked" header is not allowed.
    """

    location: str = pydantic.Field()
    """
    Specifies URI location at which the update server can be reached.
    """

    request_type: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="requestType"),
        pydantic.Field(alias="requestType", description='currently always "custom"'),
    ]
    """
    currently always "custom"
    """

    schema_: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="schema"),
        pydantic.Field(
            alias="schema", description="Denotes what type of schema the update procedure uses. (Currently not used)"
        ),
    ]
    """
    Denotes what type of schema the update procedure uses. (Currently not used)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
