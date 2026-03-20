def test_sample():
    s = UnifiedSample("a.mp4", "q", "a")
    assert s.video_path.endswith(".mp4")

if __name__ == "__main__":
    test_sample()
    print("All tests passed!")