

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReconstructionStatus(enum.StrEnum):
    QUEUED = "queued"
    DOWNLOADING = "downloading"
    EXTRACTING_FEATURES = "extracting_features"
    MATCHING_FEATURES = "matching_features"
    TRAINING_OPQ_MATRIX = "training_opq_matrix"
    TRAINING_PRODUCT_QUANTIZER = "training_product_quantizer"
    VERIFYING_GEOMETRY = "verifying_geometry"
    RECONSTRUCTING = "reconstructing"
    UPLOADING = "uploading"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELLED = "cancelled"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        downloading: typing.Callable[[], T_Result],
        extracting_features: typing.Callable[[], T_Result],
        matching_features: typing.Callable[[], T_Result],
        training_opq_matrix: typing.Callable[[], T_Result],
        training_product_quantizer: typing.Callable[[], T_Result],
        verifying_geometry: typing.Callable[[], T_Result],
        reconstructing: typing.Callable[[], T_Result],
        uploading: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReconstructionStatus.QUEUED:
            return queued()
        if self is ReconstructionStatus.DOWNLOADING:
            return downloading()
        if self is ReconstructionStatus.EXTRACTING_FEATURES:
            return extracting_features()
        if self is ReconstructionStatus.MATCHING_FEATURES:
            return matching_features()
        if self is ReconstructionStatus.TRAINING_OPQ_MATRIX:
            return training_opq_matrix()
        if self is ReconstructionStatus.TRAINING_PRODUCT_QUANTIZER:
            return training_product_quantizer()
        if self is ReconstructionStatus.VERIFYING_GEOMETRY:
            return verifying_geometry()
        if self is ReconstructionStatus.RECONSTRUCTING:
            return reconstructing()
        if self is ReconstructionStatus.UPLOADING:
            return uploading()
        if self is ReconstructionStatus.SUCCEEDED:
            return succeeded()
        if self is ReconstructionStatus.FAILED:
            return failed()
        if self is ReconstructionStatus.CANCELLED:
            return cancelled()
