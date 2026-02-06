from camera_service.buffer import CircularFrameBuffer


def test_buffer_ring_behavior() -> None:
    buf = CircularFrameBuffer(max_frames=2)
    buf.append(1)
    buf.append(2)
    buf.append(3)
    assert buf.snapshot() == [2, 3]
