from typing import List
from torch.utils.data import Dataset
from .video_qa import VideoQA as VQA

class VideoQADataset(Dataset):
    def __init__(self, source: str, vids: List[str] = None):
        self.source = source
        from .. import adapters
        adapter = adapters[source]
        self.samples = adapter.build_all(vids)

    def __len__(self) -> int:
        return len(self.samples)

    def __getitem__(self, index: int):
        sample = self.samples[index]
        return {
            "video_path": sample.video_path,
            "question": sample.question_text,
            "answer": sample.answer_text,
        }