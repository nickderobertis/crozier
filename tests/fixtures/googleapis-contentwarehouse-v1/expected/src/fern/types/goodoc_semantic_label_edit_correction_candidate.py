

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class GoodocSemanticLabelEditCorrectionCandidate(UniversalBaseModel):
    """
    If there is more than one edit correction candidate, store all the candidates here. This helps a manual correction utility fire the right kind of question with the relevant options.
    """

    edited_word: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="EditedWord"), pydantic.Field(alias="EditedWord")
    ] = None
    probability: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="Probability"), pydantic.Field(alias="Probability")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
