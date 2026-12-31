

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.comment import Comment
from ..types.comment_list import CommentList
from .raw_client import AsyncRawCommentsClient, RawCommentsClient


OMIT = typing.cast(typing.Any, ...)


class CommentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCommentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCommentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCommentsClient
        """
        return self._raw_client

    def get_all_comments_of_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        include_commenter_info: typing.Optional[bool] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CommentList:
        """
        Get a list of Comments that are already added to APIs

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        include_commenter_info : typing.Optional[bool]
            Whether we need to display commentor details.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommentList
            OK.
            Comments list is returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.comments.get_all_comments_of_api(
            api_id="apiId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_all_comments_of_api(
            api_id,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            include_commenter_info=include_commenter_info,
            wso2tenant=wso2tenant,
            request_options=request_options,
        )
        return _response.data

    def add_comment_to_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        content: str,
        reply_to: typing.Optional[str] = None,
        category: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Comment:
        """
        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        content : str
            Content of the comment

        reply_to : typing.Optional[str]
            ID of the perent comment.

        category : typing.Optional[str]
            Category of the comment

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Comment
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.comments.add_comment_to_api(
            api_id="apiId",
            organization_id="organizationId",
            content="This is a comment",
        )
        """
        _response = self._raw_client.add_comment_to_api(
            api_id,
            organization_id=organization_id,
            content=content,
            reply_to=reply_to,
            category=category,
            request_options=request_options,
        )
        return _response.data

    def get_comment_of_api(
        self,
        api_id: str,
        comment_id: str,
        *,
        organization_id: str,
        include_commenter_info: typing.Optional[bool] = None,
        reply_limit: typing.Optional[int] = None,
        reply_offset: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Comment:
        """
        Get the individual comment given by a user for a certain API.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        comment_id : str
            Comment Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        include_commenter_info : typing.Optional[bool]
            Whether we need to display commentor details.

        reply_limit : typing.Optional[int]
            Maximum size of replies array to return.

        reply_offset : typing.Optional[int]
            Starting point within the complete list of replies.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Comment
            OK.
            Comment returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.comments.get_comment_of_api(
            api_id="apiId",
            comment_id="commentId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_comment_of_api(
            api_id,
            comment_id,
            organization_id=organization_id,
            include_commenter_info=include_commenter_info,
            reply_limit=reply_limit,
            reply_offset=reply_offset,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    def delete_comment(
        self,
        api_id: str,
        comment_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a Comment

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        comment_id : str
            Comment Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.comments.delete_comment(
            api_id="apiId",
            comment_id="commentId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.delete_comment(
            api_id, comment_id, organization_id=organization_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    def edit_comment_of_api(
        self,
        api_id: str,
        comment_id: str,
        *,
        organization_id: str,
        content: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Comment:
        """
        Edit the individual comment

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        comment_id : str
            Comment Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        content : typing.Optional[str]
            Content of the comment

        category : typing.Optional[str]
            Category of the comment

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Comment
            OK.
            Comment updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.comments.edit_comment_of_api(
            api_id="apiId",
            comment_id="commentId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.edit_comment_of_api(
            api_id,
            comment_id,
            organization_id=organization_id,
            content=content,
            category=category,
            request_options=request_options,
        )
        return _response.data

    def get_replies_of_comment(
        self,
        api_id: str,
        comment_id: str,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        include_commenter_info: typing.Optional[bool] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CommentList:
        """
        Get replies of a comment

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        comment_id : str
            Comment Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        include_commenter_info : typing.Optional[bool]
            Whether we need to display commentor details.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommentList
            OK.
            Comment returned.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.comments.get_replies_of_comment(
            api_id="apiId",
            comment_id="commentId",
            organization_id="organizationId",
        )
        """
        _response = self._raw_client.get_replies_of_comment(
            api_id,
            comment_id,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            include_commenter_info=include_commenter_info,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data


class AsyncCommentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCommentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCommentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCommentsClient
        """
        return self._raw_client

    async def get_all_comments_of_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        include_commenter_info: typing.Optional[bool] = None,
        wso2tenant: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CommentList:
        """
        Get a list of Comments that are already added to APIs

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        include_commenter_info : typing.Optional[bool]
            Whether we need to display commentor details.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommentList
            OK.
            Comments list is returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.comments.get_all_comments_of_api(
                api_id="apiId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_comments_of_api(
            api_id,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            include_commenter_info=include_commenter_info,
            wso2tenant=wso2tenant,
            request_options=request_options,
        )
        return _response.data

    async def add_comment_to_api(
        self,
        api_id: str,
        *,
        organization_id: str,
        content: str,
        reply_to: typing.Optional[str] = None,
        category: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Comment:
        """
        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        content : str
            Content of the comment

        reply_to : typing.Optional[str]
            ID of the perent comment.

        category : typing.Optional[str]
            Category of the comment

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Comment
            Created.
            Successful response with the newly created object as entity in the body.
            Location header contains URL of newly created entity.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.comments.add_comment_to_api(
                api_id="apiId",
                organization_id="organizationId",
                content="This is a comment",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_comment_to_api(
            api_id,
            organization_id=organization_id,
            content=content,
            reply_to=reply_to,
            category=category,
            request_options=request_options,
        )
        return _response.data

    async def get_comment_of_api(
        self,
        api_id: str,
        comment_id: str,
        *,
        organization_id: str,
        include_commenter_info: typing.Optional[bool] = None,
        reply_limit: typing.Optional[int] = None,
        reply_offset: typing.Optional[int] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Comment:
        """
        Get the individual comment given by a user for a certain API.

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        comment_id : str
            Comment Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        include_commenter_info : typing.Optional[bool]
            Whether we need to display commentor details.

        reply_limit : typing.Optional[int]
            Maximum size of replies array to return.

        reply_offset : typing.Optional[int]
            Starting point within the complete list of replies.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Comment
            OK.
            Comment returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.comments.get_comment_of_api(
                api_id="apiId",
                comment_id="commentId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_comment_of_api(
            api_id,
            comment_id,
            organization_id=organization_id,
            include_commenter_info=include_commenter_info,
            reply_limit=reply_limit,
            reply_offset=reply_offset,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data

    async def delete_comment(
        self,
        api_id: str,
        comment_id: str,
        *,
        organization_id: str,
        if_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Remove a Comment

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        comment_id : str
            Comment Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        if_match : typing.Optional[str]
            Validator for conditional requests; based on ETag.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.comments.delete_comment(
                api_id="apiId",
                comment_id="commentId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_comment(
            api_id, comment_id, organization_id=organization_id, if_match=if_match, request_options=request_options
        )
        return _response.data

    async def edit_comment_of_api(
        self,
        api_id: str,
        comment_id: str,
        *,
        organization_id: str,
        content: typing.Optional[str] = OMIT,
        category: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Comment:
        """
        Edit the individual comment

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        comment_id : str
            Comment Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        content : typing.Optional[str]
            Content of the comment

        category : typing.Optional[str]
            Category of the comment

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Comment
            OK.
            Comment updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.comments.edit_comment_of_api(
                api_id="apiId",
                comment_id="commentId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_comment_of_api(
            api_id,
            comment_id,
            organization_id=organization_id,
            content=content,
            category=category,
            request_options=request_options,
        )
        return _response.data

    async def get_replies_of_comment(
        self,
        api_id: str,
        comment_id: str,
        *,
        organization_id: str,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        include_commenter_info: typing.Optional[bool] = None,
        wso2tenant: typing.Optional[str] = None,
        if_none_match: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CommentList:
        """
        Get replies of a comment

        Parameters
        ----------
        api_id : str
            **API ID** consisting of the **UUID** of the API.

        comment_id : str
            Comment Id

        organization_id : str
            **ORGANIZATION ID** consisting the **UUID** of the organization.

        limit : typing.Optional[int]
            Maximum size of resource array to return.

        offset : typing.Optional[int]
            Starting point within the complete list of items qualified.

        include_commenter_info : typing.Optional[bool]
            Whether we need to display commentor details.

        wso2tenant : typing.Optional[str]
            For cross-tenant invocations, this is used to specify the tenant domain, where the resource need to be
              retrieved from.

        if_none_match : typing.Optional[str]
            Validator for conditional requests; based on the ETag of the formerly retrieved
            variant of the resourec.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CommentList
            OK.
            Comment returned.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.comments.get_replies_of_comment(
                api_id="apiId",
                comment_id="commentId",
                organization_id="organizationId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_replies_of_comment(
            api_id,
            comment_id,
            organization_id=organization_id,
            limit=limit,
            offset=offset,
            include_commenter_info=include_commenter_info,
            wso2tenant=wso2tenant,
            if_none_match=if_none_match,
            request_options=request_options,
        )
        return _response.data
