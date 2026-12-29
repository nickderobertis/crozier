

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class LocalizationEvaluationRead(UniversalBaseModel):
    reconstruction_id: str
    id: str
    ransac_threshold: float
    frame_timestamp: int
    updated_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    inlier_coverage: float
    created_at: dt.datetime = pydantic.Field()
    """
    datetime with the constraint that the value must have timezone info
    """

    query_image_diagonal_px: float
    reproj_error_median: float
    inlier_ratio: float
    retrieval_top_k: int
    num_inliers: int
    num_matches: int
    num_correspondences: int
    succeeded: bool
    pipeline_version: str
    err_r_deg: typing.Optional[float] = None
    err_t_m: typing.Optional[float] = None
    pnp_covariance: typing.Optional[typing.List[typing.Any]] = None
    se3residual: typing_extensions.Annotated[
        typing.Optional[typing.List[typing.Any]],
        FieldMetadata(alias="se3_residual"),
        pydantic.Field(alias="se3_residual"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
