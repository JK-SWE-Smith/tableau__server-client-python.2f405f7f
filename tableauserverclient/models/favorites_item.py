import logging

from typing import TypedDict, Union
from defusedxml.ElementTree import fromstring
from tableauserverclient.models.collection_item import CollectionItem
from tableauserverclient.models.datasource_item import DatasourceItem
from tableauserverclient.models.flow_item import FlowItem
from tableauserverclient.models.project_item import ProjectItem
from tableauserverclient.models.metric_item import MetricItem
from tableauserverclient.models.view_item import ViewItem
from tableauserverclient.models.workbook_item import WorkbookItem

from tableauserverclient.helpers.logging import logger


class FavoriteType(TypedDict):
    collections: list[CollectionItem]
    datasources: list[DatasourceItem]
    flows: list[FlowItem]
    projects: list[ProjectItem]
    metrics: list[MetricItem]
    views: list[ViewItem]
    workbooks: list[WorkbookItem]


class FavoriteItem:
    pass
