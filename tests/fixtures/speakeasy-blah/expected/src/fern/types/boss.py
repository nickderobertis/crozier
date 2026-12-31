

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2
from ..core.serialization import FieldMetadata
from .employee import Employee


class Boss(Employee):
    """
    Testing circular reference.
    """

    promoted_at: typing_extensions.Annotated[
        float, FieldMetadata(alias="promotedAt"), pydantic.Field(alias="promotedAt")
    ]
    assistant: typing.Optional[Employee] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
