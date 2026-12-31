

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .creatable import Creatable
from .operation_user_uid import OperationUserUid


class Updatable(Creatable):
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(
            alias="updatedAt",
            description="Automatically set by the server to the time the request was processed whenever the resource is updated.",
        ),
    ] = None
    """
    Automatically set by the server to the time the request was processed whenever the resource is updated.
    """

    updated_by: typing_extensions.Annotated[
        typing.Optional[OperationUserUid], FieldMetadata(alias="updatedBy"), pydantic.Field(alias="updatedBy")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
