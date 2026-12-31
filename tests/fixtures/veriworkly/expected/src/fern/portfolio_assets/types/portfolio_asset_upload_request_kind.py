

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PortfolioAssetUploadRequestKind(enum.StrEnum):
    AVATAR = "AVATAR"
    PROJECT_COVER = "PROJECT_COVER"
    SOCIAL_IMAGE = "SOCIAL_IMAGE"

    def visit(
        self,
        avatar: typing.Callable[[], T_Result],
        project_cover: typing.Callable[[], T_Result],
        social_image: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PortfolioAssetUploadRequestKind.AVATAR:
            return avatar()
        if self is PortfolioAssetUploadRequestKind.PROJECT_COVER:
            return project_cover()
        if self is PortfolioAssetUploadRequestKind.SOCIAL_IMAGE:
            return social_image()
