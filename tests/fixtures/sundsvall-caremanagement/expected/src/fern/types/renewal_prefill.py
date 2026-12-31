

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .prefilled_child import PrefilledChild


class RenewalPrefill(UniversalBaseModel):
    """
    Pre-fill data for a financial assistance renewal (renewal): household children read from Lifecare.
    """

    children: typing.Optional[typing.List[PrefilledChild]] = pydantic.Field(default=None)
    """
    Children in the household from the most recent calculation
    """

    lifecare_checked: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="lifecareChecked"),
        pydantic.Field(
            alias="lifecareChecked",
            description="True when the Lifecare lookup succeeded. False means the answer is degraded (empty children).",
        ),
    ] = None
    """
    True when the Lifecare lookup succeeded. False means the answer is degraded (empty children).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
