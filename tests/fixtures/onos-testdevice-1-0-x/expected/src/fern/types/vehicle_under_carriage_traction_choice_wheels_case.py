

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class VehicleUnderCarriageTractionChoiceWheelsCase(UniversalBaseModel):
    """
    For the wheels case
    It is good practice to name a case like *-case to make it easier to identify
    in the output.
    Each case can have any number of leafs, containers or lists beneath.
    The case itself does not appear in the model - but when you start specifying
    an item belonging to one case, it should exclude items from others.
    While cases can have some leaf names in common, it is better to distinguish
    each case by having non-clashing naming for children
    """

    number_wheels: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="number-wheels"),
        pydantic.Field(
            alias="number-wheels",
            description="number of wheels - this is mandatory, and so it will be clear which case\nis selected",
        ),
    ] = None
    """
    number of wheels - this is mandatory, and so it will be clear which case
    is selected
    """

    wheels_driven: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="wheels-driven"),
        pydantic.Field(
            alias="wheels-driven",
            description="number of wheels driven - because this has a default it could be omitted.\nIt is good practice to have at least one mandatory field or container\nin a case, as otherwise it would not be possible to know which case\nis selected if default values were omitted",
        ),
    ] = None
    """
    number of wheels driven - because this has a default it could be omitted.
    It is good practice to have at least one mandatory field or container
    in a case, as otherwise it would not be possible to know which case
    is selected if default values were omitted
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
