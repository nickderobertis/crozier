

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .operation_user_uid import OperationUserUid


class Creatable(UniversalBaseModel):
    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(
            alias="createdAt",
            description="Automatically set by the server to the time the request was processed whenever the resource was created.",
        ),
    ] = None
    """
    Automatically set by the server to the time the request was processed whenever the resource was created.
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="createdBy"), pydantic.Field(alias="createdBy")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
