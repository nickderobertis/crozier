

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class BlockingCondition(UniversalBaseModel):
    """
    Blocking Conditions
    """

    condition_id: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="conditionId"), pydantic.Field(alias="conditionId")
    ] = None
    condition_type: typing_extensions.Annotated[
        str, FieldMetadata(alias="conditionType"), pydantic.Field(alias="conditionType")
    ]
    condition_value: typing_extensions.Annotated[
        str, FieldMetadata(alias="conditionValue"), pydantic.Field(alias="conditionValue")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
