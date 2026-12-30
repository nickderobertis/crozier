

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoogleCloudDocumentaiV1DocumentRevisionHumanReview(UniversalBaseModel):
    """
    Human Review information of the document.
    """

    state: typing.Optional[str] = pydantic.Field(default=None)
    """
    Human review state. e.g. `requested`, `succeeded`, `rejected`.
    """

    state_message: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="stateMessage"),
        pydantic.Field(
            alias="stateMessage",
            description="A message providing more details about the current state of processing. For example, the rejection reason when the state is `rejected`.",
        ),
    ] = None
    """
    A message providing more details about the current state of processing. For example, the rejection reason when the state is `rejected`.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
