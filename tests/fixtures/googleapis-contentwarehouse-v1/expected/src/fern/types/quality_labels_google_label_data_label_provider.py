

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class QualityLabelsGoogleLabelDataLabelProvider(UniversalBaseModel):
    """
    If Provider group is not present the provider is the legacy classifiers (with id 0) and the label_value provided by Google is the global_label_value.
    """

    feed: typing.Optional[bool] = pydantic.Field(default=None)
    """
    This field is intended to be deprecated. If id == 0 and feed is true it means this label is from a feed. If id == 0 and feed is false, this label is from "Google" If id != 0, feed is meaningless.
    """

    id: typing.Optional[str] = pydantic.Field(default=None)
    """
    We are currently using this field to indicate an id of the set of classifiers that produced this label. This deviates from the original intention. Also see ClassifierDescription and refer to http://go/genre-labels-provider-id for further info.
    """

    label_bucket: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="labelBucket"),
        pydantic.Field(
            alias="labelBucket",
            description="A byte-size value representing 64 * (1 + global_label_value). Use it instead of global_label_value to save on label storage.",
        ),
    ] = None
    """
    A byte-size value representing 64 * (1 + global_label_value). Use it instead of global_label_value to save on label storage.
    """

    label_value: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="labelValue"), pydantic.Field(alias="labelValue")
    ] = None
    name: typing.Optional[str] = pydantic.Field(default=None)
    """
    This name will only sometimes be filled in! Frontends can in general expect this to be filled in, but it will not usually be stored in backends.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
