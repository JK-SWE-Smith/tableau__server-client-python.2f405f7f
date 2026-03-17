from datetime import datetime
from typing import Optional

from defusedxml.ElementTree import fromstring

from tableauserverclient.datetime_helpers import parse_datetime
from tableauserverclient.models.schedule_item import ScheduleItem
from tableauserverclient.models.target import Target


class TaskItem:
    """
    Represents a task item in Tableau Server. To create new tasks, see Schedules.

    Parameters
    ----------
    id_ : str
        The ID of the task.

    task_type : str
        Type of task. See TaskItem.Type for possible values.

    priority : int
        The priority of the task on the server.

    consecutive_failed_count : int
        The number of consecutive times the task has failed.

    schedule_id : str, optional
        The ID of the schedule that the task is associated with.

    schedule_item : ScheduleItem, optional
        The schedule item that the task is associated with.

    last_run_at : datetime, optional
        The last time the task was run.

    target : Target, optional
        The target of the task. This can be a workbook or a datasource.
    """

    class Type:
        ExtractRefresh = "extractRefresh"
        DataAcceleration = "dataAcceleration"
        RunFlow = "runFlow"

    # This mapping is used to convert task type returned from server
    _TASK_TYPE_MAPPING = {
        "RefreshExtractTask": Type.ExtractRefresh,
        "MaterializeViewsTask": Type.DataAcceleration,
        "RunFlowTask": Type.RunFlow,
    }

    def __init__(
        self,
        id_: str,
        task_type: str,
        priority: int,
        consecutive_failed_count: int = 0,
        schedule_id: Optional[str] = None,
        schedule_item: Optional[ScheduleItem] = None,
        last_run_at: Optional[datetime] = None,
        target: Optional[Target] = None,
    ):
        self.id = id_
        self.task_type = task_type
        self.priority = priority
        self.consecutive_failed_count = consecutive_failed_count
        self.schedule_id = schedule_id
        self.schedule_item = schedule_item
        self.last_run_at = last_run_at
        self.target = target

    def __repr__(self) -> str:
        return (
            "<Task#{id} {task_type} pri({priority}) failed({consecutive_failed_count}) schedule_id({"
            "schedule_id}) target({target})>".format(**self.__dict__)
        )

    @classmethod
    def from_response(cls, xml, ns, task_type=Type.ExtractRefresh) -> list["TaskItem"]:
        parsed_response = fromstring(xml)
        all_tasks_xml = parsed_response.findall(f".//t:task/t:{task_type}", namespaces=ns)

        all_tasks = (TaskItem._parse_element(x, ns) for x in all_tasks_xml)

        return list(all_tasks)

    @classmethod
    def _parse_element(cls, element, ns):
        """TODO: Implement this function"""
        pass

    @staticmethod
    def _translate_task_type(task_type: str) -> str:
        if task_type in TaskItem._TASK_TYPE_MAPPING:
            return TaskItem._TASK_TYPE_MAPPING[task_type]
        else:
            return task_type
