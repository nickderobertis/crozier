

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EvaluationGroupInput(UniversalBaseModel):
    name: str = pydantic.Field()
    """
    Name of the evaluation group input
    """

    evaluation_group_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="evaluationGroupId"),
        pydantic.Field(alias="evaluationGroupId", description="ID of the associated evaluation group"),
    ]
    """
    ID of the associated evaluation group
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
