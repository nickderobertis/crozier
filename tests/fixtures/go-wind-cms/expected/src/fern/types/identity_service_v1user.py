

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .identity_service_v1user_gender import IdentityServiceV1UserGender
from .identity_service_v1user_status import IdentityServiceV1UserStatus


class IdentityServiceV1User(UniversalBaseModel):
    """
    用户
    """

    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    用户ID
    """

    tenant_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="tenantId"), pydantic.Field(alias="tenantId", description="租户ID")
    ] = None
    """
    租户ID
    """

    tenant_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="tenantName"),
        pydantic.Field(alias="tenantName", description="租户名称"),
    ] = None
    """
    租户名称
    """

    org_unit_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="orgUnitId"), pydantic.Field(alias="orgUnitId", description="组织ID")
    ] = None
    """
    组织ID
    """

    org_unit_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="orgUnitIds"),
        pydantic.Field(alias="orgUnitIds", description="归属组织ID列表"),
    ] = None
    """
    归属组织ID列表
    """

    org_unit_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="orgUnitName"),
        pydantic.Field(alias="orgUnitName", description="组织名称"),
    ] = None
    """
    组织名称
    """

    org_unit_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="orgUnitNames"),
        pydantic.Field(alias="orgUnitNames", description="组织名称列表"),
    ] = None
    """
    组织名称列表
    """

    position_id: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="positionId"),
        pydantic.Field(alias="positionId", description="职位ID"),
    ] = None
    """
    职位ID
    """

    position_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="positionIds"),
        pydantic.Field(alias="positionIds", description="职位列表"),
    ] = None
    """
    职位列表
    """

    position_name: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="positionName"),
        pydantic.Field(alias="positionName", description="职位名称"),
    ] = None
    """
    职位名称
    """

    position_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="positionNames"),
        pydantic.Field(alias="positionNames", description="职位名称列表"),
    ] = None
    """
    职位名称列表
    """

    role_id: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="roleId"), pydantic.Field(alias="roleId", description="角色ID")
    ] = None
    """
    角色ID
    """

    role_ids: typing_extensions.Annotated[
        typing.Optional[typing.List[int]],
        FieldMetadata(alias="roleIds"),
        pydantic.Field(alias="roleIds", description="角色ID列表"),
    ] = None
    """
    角色ID列表
    """

    roles: typing.Optional[typing.List[str]] = pydantic.Field(default=None)
    """
    角色码列表
    """

    role_names: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="roleNames"),
        pydantic.Field(alias="roleNames", description="角色名称列表"),
    ] = None
    """
    角色名称列表
    """

    username: typing.Optional[str] = pydantic.Field(default=None)
    """
    用户名
    """

    nickname: typing.Optional[str] = pydantic.Field(default=None)
    """
    昵称
    """

    realname: typing.Optional[str] = pydantic.Field(default=None)
    """
    真实姓名
    """

    avatar: typing.Optional[str] = pydantic.Field(default=None)
    """
    头像
    """

    email: typing.Optional[str] = pydantic.Field(default=None)
    """
    邮箱
    """

    mobile: typing.Optional[str] = pydantic.Field(default=None)
    """
    手机号
    """

    telephone: typing.Optional[str] = pydantic.Field(default=None)
    """
    座机号
    """

    gender: typing.Optional[IdentityServiceV1UserGender] = pydantic.Field(default=None)
    """
    性别
    """

    address: typing.Optional[str] = pydantic.Field(default=None)
    """
    住址
    """

    region: typing.Optional[str] = pydantic.Field(default=None)
    """
    国家地区
    """

    description: typing.Optional[str] = pydantic.Field(default=None)
    """
    个人描述
    """

    remark: typing.Optional[str] = pydantic.Field(default=None)
    """
    备注
    """

    last_login_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lastLoginAt"),
        pydantic.Field(alias="lastLoginAt", description="最后登录时间"),
    ] = None
    """
    最后登录时间
    """

    last_login_ip: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="lastLoginIp"),
        pydantic.Field(alias="lastLoginIp", description="最后登录IP"),
    ] = None
    """
    最后登录IP
    """

    status: typing.Optional[IdentityServiceV1UserStatus] = pydantic.Field(default=None)
    """
    状态
    """

    locked_until: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="lockedUntil"),
        pydantic.Field(alias="lockedUntil", description="锁定截止时间"),
    ] = None
    """
    锁定截止时间
    """

    followers: typing.Optional[str] = pydantic.Field(default=None)
    """
    粉丝数
    """

    following: typing.Optional[str] = pydantic.Field(default=None)
    """
    关注数
    """

    post_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="postCount"), pydantic.Field(alias="postCount", description="发帖数")
    ] = None
    """
    发帖数
    """

    comment_count: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="commentCount"),
        pydantic.Field(alias="commentCount", description="评论数"),
    ] = None
    """
    评论数
    """

    like_count: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="likeCount"), pydantic.Field(alias="likeCount", description="获赞数")
    ] = None
    """
    获赞数
    """

    created_by: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="createdBy"),
        pydantic.Field(alias="createdBy", description="创建者用户ID"),
    ] = None
    """
    创建者用户ID
    """

    updated_by: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="updatedBy"),
        pydantic.Field(alias="updatedBy", description="更新者用户ID"),
    ] = None
    """
    更新者用户ID
    """

    deleted_by: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="deletedBy"),
        pydantic.Field(alias="deletedBy", description="删除者用户ID"),
    ] = None
    """
    删除者用户ID
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="createdAt"),
        pydantic.Field(alias="createdAt", description="创建时间"),
    ] = None
    """
    创建时间
    """

    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="updatedAt"),
        pydantic.Field(alias="updatedAt", description="更新时间"),
    ] = None
    """
    更新时间
    """

    deleted_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime],
        FieldMetadata(alias="deletedAt"),
        pydantic.Field(alias="deletedAt", description="删除时间"),
    ] = None
    """
    删除时间
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
