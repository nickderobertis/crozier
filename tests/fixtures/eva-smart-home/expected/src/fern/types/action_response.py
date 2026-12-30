

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class ActionResponse(UniversalBaseModel):
    action_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="actionId"),
        pydantic.Field(
            alias="actionId", description="Asynchronous action identifier returned by observed write calls."
        ),
    ] = None
    """
    Asynchronous action identifier returned by observed write calls.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
