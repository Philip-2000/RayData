import pytest

@pytest.mark.load
@pytest.mark.parametrize("source,vid", [
    ("Egoschema", "0074f737-11cb-497d-8d07-77c3a8127391"),
    ("Egoschema", "00b9a0de-c59e-49cb-a127-6081e2fb8c8e"),
    ("Egoschema", "00f93e1e-cf4e-4835-88b4-4ad68216e86f"),
])
def test_video_qa(source, vid):
    import RayData
    from RayData import VideoQA as RD_VQA
    RD_VQA(source, vid).validate()

@pytest.mark.load
@pytest.mark.parametrize("source, l", [
    ("Egoschema", 500)
])
def test_video_qa_dataset(source, l):
    import RayData, os
    from RayData import VideoQADataset as RD_VQA_Dataset
    dataset = RD_VQA_Dataset(source)
    assert len(dataset) == l, f"Expected dataset length to be {l}, but got {len(dataset)}"
    for d in dataset:
        assert isinstance(d["video_path"], str) and os.path.exists(d["video_path"]), f"video_path should be a valid path to a video file, but got {d['video_path']}"
        assert isinstance(d["question"], str), f"question should be a string, but got {type(d['question'])}"
        assert isinstance(d["answer"], str), f"answer should be a string, but got {type(d['answer'])}"
    
        