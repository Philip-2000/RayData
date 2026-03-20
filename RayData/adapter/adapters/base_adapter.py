from typing import Iterable
import json
from ...core.video_qa import VideoQA

class BaseAdapter:
    json_content: dict = None
    info_content: dict = None
    dataset_name: str = ""
    
    def __init__(self, dataset_name: str = "", info_content: dict = None, json_content: dict = None):
        self.dataset_name = dataset_name
        self.info_content = info_content
        self.json_content = json_content

    def warm_up(self) -> None:
        self.json_content = json.load(open(self.info_content["info_json_path"], "r"))

    @property
    def name(self) -> str:
        return f"{self.dataset_name}'s adapter"

    def __call__(self) -> Iterable[VideoQA]:
        assert AssertionError("This function is the main function of the adapter, which is aimed to load raw data and convert them into unified samples name \"VideoQA\". However, the specific implementation of this function is up to the user, and it can be implemented in any way that can load raw data and convert them into unified samples. The only requirement is that it should return an iterable of VideoQA samples.")
        