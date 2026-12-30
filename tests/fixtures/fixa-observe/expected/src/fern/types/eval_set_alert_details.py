

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class EvalSetAlertDetails(UniversalBaseModel):
    evaluation_group_id: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="evaluationGroupId"),
        pydantic.Field(alias="evaluationGroupId", description="ID of the evaluation group"),
    ]
    """
    ID of the evaluation group
    """

    trigger: typing.Optional[bool] = pydantic.Field(default=None)
    """
    Trigger condition for the eval set
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
