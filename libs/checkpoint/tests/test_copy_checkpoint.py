import pytest

from langgraph.checkpoint.base import Checkpoint, copy_checkpoint


@pytest.mark.parametrize("channels", [[], ["a"], None])
def test_copy_checkpoint_updated_channels(channels: list[str] | None) -> None:
    checkpoint = Checkpoint(
        v=1,
        ts="2026-01-01T00:00:00Z",
        id="checkpoint",
        channel_values={},
        channel_versions={},
        versions_seen={},
        updated_channels=channels,
    )
    copied = copy_checkpoint(checkpoint)
    if channels is None:
        assert copied["updated_channels"] is None
    else:
        assert copied["updated_channels"] == channels
        assert copied["updated_channels"] is not channels
        copied_channels = copied["updated_channels"]
        assert copied_channels is not None
        original_channels = channels.copy()
        copied_channels.append("new")
        assert checkpoint["updated_channels"] == original_channels
