

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudContentwarehouseV1EnumTypeOptions(UniversalBaseModel):
    """
    Configurations for an enum/categorical property.
    """

    possible_values: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="possibleValues"),
        pydantic.Field(alias="possibleValues", description="Required. List of possible enum values."),
    ] = None
    """
    Required. List of possible enum values.
    """

    validation_check_disabled: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="validationCheckDisabled"),
        pydantic.Field(
            alias="validationCheckDisabled",
            description="Make sure the Enum property value provided in the document is in the possile value list during document creation. The validation check runs by default.",
        ),
    ] = None
    """
    Make sure the Enum property value provided in the document is in the possile value list during document creation. The validation check runs by default.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
