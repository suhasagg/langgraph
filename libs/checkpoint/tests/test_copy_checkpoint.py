import pytest

from langgraph.checkpoint.base import Checkpoint, copy_checkpoint


@pytest.mark.parametrize("channels", [["a"], [], None])
def test_copy_checkpoint_owns_updated_channels(channels: list[str] | None) -> None:
    original = Checkpoint(
        v=1,
        ts="2026-01-01T00:00:00Z",
        id="example",
        channel_values={},
        channel_versions={},
        versions_seen={},
        updated_channels=channels,
    )

    copied = copy_checkpoint(original)

    assert copied["updated_channels"] == original["updated_channels"]
    if channels is not None:
        assert copied["updated_channels"] is not original["updated_channels"]
        assert copied["updated_channels"] is not None
        expected = channels.copy()
        copied["updated_channels"].append("b")
        assert original["updated_channels"] == expected
    else:
        assert copied["updated_channels"] is None
