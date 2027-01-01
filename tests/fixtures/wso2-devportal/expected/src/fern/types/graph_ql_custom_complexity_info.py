

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GraphQlCustomComplexityInfo(UniversalBaseModel):
    type: str = pydantic.Field()
    """
    The type found within the schema of the API
    """

    field: str = pydantic.Field()
    """
    The field which is found under the type within the schema of the API
    """

    complexity_value: typing_extensions.Annotated[
        int,
        FieldMetadata(alias="complexityValue"),
        pydantic.Field(
            alias="complexityValue",
            description="The complexity value allocated for the associated field under the specified type",
        ),
    ]
    """
    The complexity value allocated for the associated field under the specified type
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
