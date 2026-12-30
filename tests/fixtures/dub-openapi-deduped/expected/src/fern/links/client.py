

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_links_count_request_group_by import GetLinksCountRequestGroupBy
from ..types.link_geo_targeting import LinkGeoTargeting
from ..types.link_schema import LinkSchema
from .raw_client import AsyncRawLinksClient, RawLinksClient
from .types.bulk_create_links_request_item import BulkCreateLinksRequestItem
from .types.bulk_delete_links_response import BulkDeleteLinksResponse
from .types.bulk_update_links_request_data import BulkUpdateLinksRequestData
from .types.create_link_request_tag_ids import CreateLinkRequestTagIds
from .types.create_link_request_tag_names import CreateLinkRequestTagNames
from .types.delete_link_response import DeleteLinkResponse
from .types.get_links_request_sort import GetLinksRequestSort
from .types.update_link_request_tag_ids import UpdateLinkRequestTagIds
from .types.update_link_request_tag_names import UpdateLinkRequestTagNames
from .types.upsert_link_request_tag_ids import UpsertLinkRequestTagIds
from .types.upsert_link_request_tag_names import UpsertLinkRequestTagNames


OMIT = typing.cast(typing.Any, ...)


class LinksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLinksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLinksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLinksClient
        """
        return self._raw_client

    def get_links(
        self,
        *,
        domain: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_names: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        show_archived: typing.Optional[bool] = None,
        with_tags: typing.Optional[bool] = None,
        sort: typing.Optional[GetLinksRequestSort] = None,
        page: typing.Optional[float] = None,
        page_size: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LinkSchema]:
        """
        Retrieve a paginated list of links for the authenticated workspace.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to filter the links by.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to filter the links by.

        tag_names : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The unique name of the tags assigned to the short link (case insensitive).

        search : typing.Optional[str]
            The search term to filter the links by. The search term will be matched against the short link slug and the destination url.

        user_id : typing.Optional[str]
            The user ID to filter the links by.

        show_archived : typing.Optional[bool]
            Whether to include archived links in the response. Defaults to `false` if not provided.

        with_tags : typing.Optional[bool]
            DEPRECATED. Filter for links that have at least one tag assigned to them.

        sort : typing.Optional[GetLinksRequestSort]
            The field to sort the links by. The default is `createdAt`, and sort order is always descending.

        page : typing.Optional[float]
            The page number for pagination.

        page_size : typing.Optional[float]
            The number of items per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LinkSchema]
            A list of links

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.get_links(
            page=1.0,
            page_size=50.0,
        )
        """
        _response = self._raw_client.get_links(
            domain=domain,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            search=search,
            user_id=user_id,
            show_archived=show_archived,
            with_tags=with_tags,
            sort=sort,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    def create_link(
        self,
        *,
        url: str,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[CreateLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[CreateLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkSchema:
        """
        Create a new link for the authenticated workspace.

        Parameters
        ----------
        url : str
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[CreateLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[CreateLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkSchema
            The created link

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.create_link(
            url="https://google.com",
        )
        """
        _response = self._raw_client.create_link(
            url=url,
            domain=domain,
            key=key,
            external_id=external_id,
            prefix=prefix,
            track_conversion=track_conversion,
            archived=archived,
            public_stats=public_stats,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            comments=comments,
            expires_at=expires_at,
            expired_url=expired_url,
            password=password,
            proxy=proxy,
            title=title,
            description=description,
            image=image,
            video=video,
            rewrite=rewrite,
            ios=ios,
            android=android,
            geo=geo,
            do_index=do_index,
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            utm_term=utm_term,
            utm_content=utm_content,
            ref=ref,
            program_id=program_id,
            webhook_ids=webhook_ids,
            request_options=request_options,
        )
        return _response.data

    def get_links_count(
        self,
        *,
        domain: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_names: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        show_archived: typing.Optional[bool] = None,
        with_tags: typing.Optional[bool] = None,
        group_by: typing.Optional[GetLinksCountRequestGroupBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> float:
        """
        Retrieve the number of links for the authenticated workspace.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to filter the links by.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to filter the links by.

        tag_names : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The unique name of the tags assigned to the short link (case insensitive).

        search : typing.Optional[str]
            The search term to filter the links by. The search term will be matched against the short link slug and the destination url.

        user_id : typing.Optional[str]
            The user ID to filter the links by.

        show_archived : typing.Optional[bool]
            Whether to include archived links in the response. Defaults to `false` if not provided.

        with_tags : typing.Optional[bool]
            DEPRECATED. Filter for links that have at least one tag assigned to them.

        group_by : typing.Optional[GetLinksCountRequestGroupBy]
            The field to group the links by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        float
            A list of links

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.get_links_count()
        """
        _response = self._raw_client.get_links_count(
            domain=domain,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            search=search,
            user_id=user_id,
            show_archived=show_archived,
            with_tags=with_tags,
            group_by=group_by,
            request_options=request_options,
        )
        return _response.data

    def get_link_info(
        self,
        *,
        domain: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        link_id: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkSchema:
        """
        Retrieve the info for a link.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain of the link to retrieve. E.g. for `d.to/github`, the domain is `d.to`.

        key : typing.Optional[str]
            The key of the link to retrieve. E.g. for `d.to/github`, the key is `github`.

        link_id : typing.Optional[str]
            The unique ID of the short link.

        external_id : typing.Optional[str]
            This is the ID of the link in the your database.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkSchema
            The retrieved link

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.get_link_info(
            link_id="clux0rgak00011...",
            external_id="123456",
        )
        """
        _response = self._raw_client.get_link_info(
            domain=domain, key=key, link_id=link_id, external_id=external_id, request_options=request_options
        )
        return _response.data

    def delete_link(
        self, link_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteLinkResponse:
        """
        Delete a link for the authenticated workspace.

        Parameters
        ----------
        link_id : str
            The id of the link to delete. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteLinkResponse
            The deleted link ID.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.delete_link(
            link_id="linkId",
        )
        """
        _response = self._raw_client.delete_link(link_id, request_options=request_options)
        return _response.data

    def update_link(
        self,
        link_id: str,
        *,
        url: typing.Optional[str] = OMIT,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[UpdateLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[UpdateLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkSchema:
        """
        Update a link for the authenticated workspace. If there's no change, returns it as it is.

        Parameters
        ----------
        link_id : str
            The id of the link to update. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.

        url : typing.Optional[str]
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[UpdateLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[UpdateLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkSchema
            The updated link

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.update_link(
            link_id="linkId",
        )
        """
        _response = self._raw_client.update_link(
            link_id,
            url=url,
            domain=domain,
            key=key,
            external_id=external_id,
            prefix=prefix,
            track_conversion=track_conversion,
            archived=archived,
            public_stats=public_stats,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            comments=comments,
            expires_at=expires_at,
            expired_url=expired_url,
            password=password,
            proxy=proxy,
            title=title,
            description=description,
            image=image,
            video=video,
            rewrite=rewrite,
            ios=ios,
            android=android,
            geo=geo,
            do_index=do_index,
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            utm_term=utm_term,
            utm_content=utm_content,
            ref=ref,
            program_id=program_id,
            webhook_ids=webhook_ids,
            request_options=request_options,
        )
        return _response.data

    def bulk_create_links(
        self,
        *,
        request: typing.Sequence[BulkCreateLinksRequestItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LinkSchema]:
        """
        Bulk create up to 100 links for the authenticated workspace.

        Parameters
        ----------
        request : typing.Sequence[BulkCreateLinksRequestItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LinkSchema]
            The created links

        Examples
        --------
        from fern.links import BulkCreateLinksRequestItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.bulk_create_links(
            request=[
                BulkCreateLinksRequestItem(
                    url="https://google.com",
                )
            ],
        )
        """
        _response = self._raw_client.bulk_create_links(request=request, request_options=request_options)
        return _response.data

    def bulk_delete_links(
        self,
        *,
        link_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkDeleteLinksResponse:
        """
        Bulk delete up to 100 links for the authenticated workspace.

        Parameters
        ----------
        link_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Comma-separated list of link IDs to delete. Maximum of 100 IDs. Non-existing IDs will be ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkDeleteLinksResponse
            The deleted links count.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.bulk_delete_links(
            link_ids=["clux0rgak00011...", "clux0rgak00022..."],
        )
        """
        _response = self._raw_client.bulk_delete_links(link_ids=link_ids, request_options=request_options)
        return _response.data

    def bulk_update_links(
        self,
        *,
        data: BulkUpdateLinksRequestData,
        link_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        external_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LinkSchema]:
        """
        Bulk update up to 100 links with the same data for the authenticated workspace.

        Parameters
        ----------
        data : BulkUpdateLinksRequestData

        link_ids : typing.Optional[typing.Sequence[str]]
            The IDs of the links to update. Takes precedence over `externalIds`.

        external_ids : typing.Optional[typing.Sequence[str]]
            The external IDs of the links to update as stored in your database.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LinkSchema]
            The updated links

        Examples
        --------
        from fern.links import BulkUpdateLinksRequestData

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.bulk_update_links(
            data=BulkUpdateLinksRequestData(),
        )
        """
        _response = self._raw_client.bulk_update_links(
            data=data, link_ids=link_ids, external_ids=external_ids, request_options=request_options
        )
        return _response.data

    def upsert_link(
        self,
        *,
        url: str,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[UpsertLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[UpsertLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkSchema:
        """
        Upsert a link for the authenticated workspace by its URL. If a link with the same URL already exists, return it (or update it if there are any changes). Otherwise, a new link will be created.

        Parameters
        ----------
        url : str
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[UpsertLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[UpsertLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkSchema
            The upserted link

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.links.upsert_link(
            url="https://google.com",
        )
        """
        _response = self._raw_client.upsert_link(
            url=url,
            domain=domain,
            key=key,
            external_id=external_id,
            prefix=prefix,
            track_conversion=track_conversion,
            archived=archived,
            public_stats=public_stats,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            comments=comments,
            expires_at=expires_at,
            expired_url=expired_url,
            password=password,
            proxy=proxy,
            title=title,
            description=description,
            image=image,
            video=video,
            rewrite=rewrite,
            ios=ios,
            android=android,
            geo=geo,
            do_index=do_index,
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            utm_term=utm_term,
            utm_content=utm_content,
            ref=ref,
            program_id=program_id,
            webhook_ids=webhook_ids,
            request_options=request_options,
        )
        return _response.data


class AsyncLinksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLinksClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLinksClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLinksClient
        """
        return self._raw_client

    async def get_links(
        self,
        *,
        domain: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_names: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        show_archived: typing.Optional[bool] = None,
        with_tags: typing.Optional[bool] = None,
        sort: typing.Optional[GetLinksRequestSort] = None,
        page: typing.Optional[float] = None,
        page_size: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LinkSchema]:
        """
        Retrieve a paginated list of links for the authenticated workspace.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to filter the links by.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to filter the links by.

        tag_names : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The unique name of the tags assigned to the short link (case insensitive).

        search : typing.Optional[str]
            The search term to filter the links by. The search term will be matched against the short link slug and the destination url.

        user_id : typing.Optional[str]
            The user ID to filter the links by.

        show_archived : typing.Optional[bool]
            Whether to include archived links in the response. Defaults to `false` if not provided.

        with_tags : typing.Optional[bool]
            DEPRECATED. Filter for links that have at least one tag assigned to them.

        sort : typing.Optional[GetLinksRequestSort]
            The field to sort the links by. The default is `createdAt`, and sort order is always descending.

        page : typing.Optional[float]
            The page number for pagination.

        page_size : typing.Optional[float]
            The number of items per page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LinkSchema]
            A list of links

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.get_links(
                page=1.0,
                page_size=50.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_links(
            domain=domain,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            search=search,
            user_id=user_id,
            show_archived=show_archived,
            with_tags=with_tags,
            sort=sort,
            page=page,
            page_size=page_size,
            request_options=request_options,
        )
        return _response.data

    async def create_link(
        self,
        *,
        url: str,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[CreateLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[CreateLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkSchema:
        """
        Create a new link for the authenticated workspace.

        Parameters
        ----------
        url : str
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[CreateLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[CreateLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkSchema
            The created link

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.create_link(
                url="https://google.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_link(
            url=url,
            domain=domain,
            key=key,
            external_id=external_id,
            prefix=prefix,
            track_conversion=track_conversion,
            archived=archived,
            public_stats=public_stats,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            comments=comments,
            expires_at=expires_at,
            expired_url=expired_url,
            password=password,
            proxy=proxy,
            title=title,
            description=description,
            image=image,
            video=video,
            rewrite=rewrite,
            ios=ios,
            android=android,
            geo=geo,
            do_index=do_index,
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            utm_term=utm_term,
            utm_content=utm_content,
            ref=ref,
            program_id=program_id,
            webhook_ids=webhook_ids,
            request_options=request_options,
        )
        return _response.data

    async def get_links_count(
        self,
        *,
        domain: typing.Optional[str] = None,
        tag_id: typing.Optional[str] = None,
        tag_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        tag_names: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        search: typing.Optional[str] = None,
        user_id: typing.Optional[str] = None,
        show_archived: typing.Optional[bool] = None,
        with_tags: typing.Optional[bool] = None,
        group_by: typing.Optional[GetLinksCountRequestGroupBy] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> float:
        """
        Retrieve the number of links for the authenticated workspace.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain to filter the links by. E.g. `ac.me`. If not provided, all links for the workspace will be returned.

        tag_id : typing.Optional[str]
            Deprecated. Use `tagIds` instead. The tag ID to filter the links by.

        tag_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The tag IDs to filter the links by.

        tag_names : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            The unique name of the tags assigned to the short link (case insensitive).

        search : typing.Optional[str]
            The search term to filter the links by. The search term will be matched against the short link slug and the destination url.

        user_id : typing.Optional[str]
            The user ID to filter the links by.

        show_archived : typing.Optional[bool]
            Whether to include archived links in the response. Defaults to `false` if not provided.

        with_tags : typing.Optional[bool]
            DEPRECATED. Filter for links that have at least one tag assigned to them.

        group_by : typing.Optional[GetLinksCountRequestGroupBy]
            The field to group the links by.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        float
            A list of links

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.get_links_count()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_links_count(
            domain=domain,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            search=search,
            user_id=user_id,
            show_archived=show_archived,
            with_tags=with_tags,
            group_by=group_by,
            request_options=request_options,
        )
        return _response.data

    async def get_link_info(
        self,
        *,
        domain: typing.Optional[str] = None,
        key: typing.Optional[str] = None,
        link_id: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkSchema:
        """
        Retrieve the info for a link.

        Parameters
        ----------
        domain : typing.Optional[str]
            The domain of the link to retrieve. E.g. for `d.to/github`, the domain is `d.to`.

        key : typing.Optional[str]
            The key of the link to retrieve. E.g. for `d.to/github`, the key is `github`.

        link_id : typing.Optional[str]
            The unique ID of the short link.

        external_id : typing.Optional[str]
            This is the ID of the link in the your database.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkSchema
            The retrieved link

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.get_link_info(
                link_id="clux0rgak00011...",
                external_id="123456",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_link_info(
            domain=domain, key=key, link_id=link_id, external_id=external_id, request_options=request_options
        )
        return _response.data

    async def delete_link(
        self, link_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteLinkResponse:
        """
        Delete a link for the authenticated workspace.

        Parameters
        ----------
        link_id : str
            The id of the link to delete. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteLinkResponse
            The deleted link ID.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.delete_link(
                link_id="linkId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_link(link_id, request_options=request_options)
        return _response.data

    async def update_link(
        self,
        link_id: str,
        *,
        url: typing.Optional[str] = OMIT,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[UpdateLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[UpdateLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkSchema:
        """
        Update a link for the authenticated workspace. If there's no change, returns it as it is.

        Parameters
        ----------
        link_id : str
            The id of the link to update. You may use either `linkId` (obtained via `/links/info` endpoint) or `externalId` prefixed with `ext_`.

        url : typing.Optional[str]
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[UpdateLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[UpdateLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkSchema
            The updated link

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.update_link(
                link_id="linkId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_link(
            link_id,
            url=url,
            domain=domain,
            key=key,
            external_id=external_id,
            prefix=prefix,
            track_conversion=track_conversion,
            archived=archived,
            public_stats=public_stats,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            comments=comments,
            expires_at=expires_at,
            expired_url=expired_url,
            password=password,
            proxy=proxy,
            title=title,
            description=description,
            image=image,
            video=video,
            rewrite=rewrite,
            ios=ios,
            android=android,
            geo=geo,
            do_index=do_index,
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            utm_term=utm_term,
            utm_content=utm_content,
            ref=ref,
            program_id=program_id,
            webhook_ids=webhook_ids,
            request_options=request_options,
        )
        return _response.data

    async def bulk_create_links(
        self,
        *,
        request: typing.Sequence[BulkCreateLinksRequestItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LinkSchema]:
        """
        Bulk create up to 100 links for the authenticated workspace.

        Parameters
        ----------
        request : typing.Sequence[BulkCreateLinksRequestItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LinkSchema]
            The created links

        Examples
        --------
        import asyncio

        from fern.links import BulkCreateLinksRequestItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.bulk_create_links(
                request=[
                    BulkCreateLinksRequestItem(
                        url="https://google.com",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_create_links(request=request, request_options=request_options)
        return _response.data

    async def bulk_delete_links(
        self,
        *,
        link_ids: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BulkDeleteLinksResponse:
        """
        Bulk delete up to 100 links for the authenticated workspace.

        Parameters
        ----------
        link_ids : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Comma-separated list of link IDs to delete. Maximum of 100 IDs. Non-existing IDs will be ignored.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BulkDeleteLinksResponse
            The deleted links count.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.bulk_delete_links(
                link_ids=["clux0rgak00011...", "clux0rgak00022..."],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_delete_links(link_ids=link_ids, request_options=request_options)
        return _response.data

    async def bulk_update_links(
        self,
        *,
        data: BulkUpdateLinksRequestData,
        link_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        external_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[LinkSchema]:
        """
        Bulk update up to 100 links with the same data for the authenticated workspace.

        Parameters
        ----------
        data : BulkUpdateLinksRequestData

        link_ids : typing.Optional[typing.Sequence[str]]
            The IDs of the links to update. Takes precedence over `externalIds`.

        external_ids : typing.Optional[typing.Sequence[str]]
            The external IDs of the links to update as stored in your database.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[LinkSchema]
            The updated links

        Examples
        --------
        import asyncio

        from fern.links import BulkUpdateLinksRequestData

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.bulk_update_links(
                data=BulkUpdateLinksRequestData(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.bulk_update_links(
            data=data, link_ids=link_ids, external_ids=external_ids, request_options=request_options
        )
        return _response.data

    async def upsert_link(
        self,
        *,
        url: str,
        domain: typing.Optional[str] = OMIT,
        key: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        track_conversion: typing.Optional[bool] = OMIT,
        archived: typing.Optional[bool] = OMIT,
        public_stats: typing.Optional[bool] = OMIT,
        tag_id: typing.Optional[str] = OMIT,
        tag_ids: typing.Optional[UpsertLinkRequestTagIds] = OMIT,
        tag_names: typing.Optional[UpsertLinkRequestTagNames] = OMIT,
        comments: typing.Optional[str] = OMIT,
        expires_at: typing.Optional[str] = OMIT,
        expired_url: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        proxy: typing.Optional[bool] = OMIT,
        title: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        image: typing.Optional[str] = OMIT,
        video: typing.Optional[str] = OMIT,
        rewrite: typing.Optional[bool] = OMIT,
        ios: typing.Optional[str] = OMIT,
        android: typing.Optional[str] = OMIT,
        geo: typing.Optional[LinkGeoTargeting] = OMIT,
        do_index: typing.Optional[bool] = OMIT,
        utm_source: typing.Optional[str] = OMIT,
        utm_medium: typing.Optional[str] = OMIT,
        utm_campaign: typing.Optional[str] = OMIT,
        utm_term: typing.Optional[str] = OMIT,
        utm_content: typing.Optional[str] = OMIT,
        ref: typing.Optional[str] = OMIT,
        program_id: typing.Optional[str] = OMIT,
        webhook_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> LinkSchema:
        """
        Upsert a link for the authenticated workspace by its URL. If a link with the same URL already exists, return it (or update it if there are any changes). Otherwise, a new link will be created.

        Parameters
        ----------
        url : str
            The destination URL of the short link.

        domain : typing.Optional[str]
            The domain of the short link. If not provided, the primary domain for the workspace will be used (or `dub.sh` if the workspace has no domains).

        key : typing.Optional[str]
            The short link slug. If not provided, a random 7-character slug will be generated.

        external_id : typing.Optional[str]
            This is the ID of the link in your database. If set, it can be used to identify the link in the future. Must be prefixed with `ext_` when passed as a query parameter.

        prefix : typing.Optional[str]
            The prefix of the short link slug for randomly-generated keys (e.g. if prefix is `/c/`, generated keys will be in the `/c/:key` format). Will be ignored if `key` is provided.

        track_conversion : typing.Optional[bool]
            Whether to track conversions for the short link.

        archived : typing.Optional[bool]
            Whether the short link is archived.

        public_stats : typing.Optional[bool]
            Deprecated: Use `dashboard` instead. Whether the short link's stats are publicly accessible.

        tag_id : typing.Optional[str]
            The unique ID of the tag assigned to the short link. This field is deprecated – use `tagIds` instead.

        tag_ids : typing.Optional[UpsertLinkRequestTagIds]
            The unique IDs of the tags assigned to the short link.

        tag_names : typing.Optional[UpsertLinkRequestTagNames]
            The unique name of the tags assigned to the short link (case insensitive).

        comments : typing.Optional[str]
            The comments for the short link.

        expires_at : typing.Optional[str]
            The date and time when the short link will expire at.

        expired_url : typing.Optional[str]
            The URL to redirect to when the short link has expired.

        password : typing.Optional[str]
            The password required to access the destination URL of the short link.

        proxy : typing.Optional[bool]
            Whether the short link uses Custom Social Media Cards feature.

        title : typing.Optional[str]
            The custom link preview title (og:title). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        description : typing.Optional[str]
            The custom link preview description (og:description). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        image : typing.Optional[str]
            The custom link preview image (og:image). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        video : typing.Optional[str]
            The custom link preview video (og:video). Will be used for Custom Social Media Cards if `proxy` is true. Learn more: https://d.to/og

        rewrite : typing.Optional[bool]
            Whether the short link uses link cloaking.

        ios : typing.Optional[str]
            The iOS destination URL for the short link for iOS device targeting.

        android : typing.Optional[str]
            The Android destination URL for the short link for Android device targeting.

        geo : typing.Optional[LinkGeoTargeting]

        do_index : typing.Optional[bool]
            Allow search engines to index your short link. Defaults to `false` if not provided. Learn more: https://d.to/noindex

        utm_source : typing.Optional[str]
            The UTM source of the short link. If set, this will populate or override the UTM source in the destination URL.

        utm_medium : typing.Optional[str]
            The UTM medium of the short link. If set, this will populate or override the UTM medium in the destination URL.

        utm_campaign : typing.Optional[str]
            The UTM campaign of the short link. If set, this will populate or override the UTM campaign in the destination URL.

        utm_term : typing.Optional[str]
            The UTM term of the short link. If set, this will populate or override the UTM term in the destination URL.

        utm_content : typing.Optional[str]
            The UTM content of the short link. If set, this will populate or override the UTM content in the destination URL.

        ref : typing.Optional[str]
            The referral tag of the short link. If set, this will populate or override the `ref` query parameter in the destination URL.

        program_id : typing.Optional[str]
            The ID of the program the short link is associated with.

        webhook_ids : typing.Optional[typing.Sequence[str]]
            An array of webhook IDs to trigger when the link is clicked. These webhooks will receive click event data.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LinkSchema
            The upserted link

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.links.upsert_link(
                url="https://google.com",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upsert_link(
            url=url,
            domain=domain,
            key=key,
            external_id=external_id,
            prefix=prefix,
            track_conversion=track_conversion,
            archived=archived,
            public_stats=public_stats,
            tag_id=tag_id,
            tag_ids=tag_ids,
            tag_names=tag_names,
            comments=comments,
            expires_at=expires_at,
            expired_url=expired_url,
            password=password,
            proxy=proxy,
            title=title,
            description=description,
            image=image,
            video=video,
            rewrite=rewrite,
            ios=ios,
            android=android,
            geo=geo,
            do_index=do_index,
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            utm_term=utm_term,
            utm_content=utm_content,
            ref=ref,
            program_id=program_id,
            webhook_ids=webhook_ids,
            request_options=request_options,
        )
        return _response.data
