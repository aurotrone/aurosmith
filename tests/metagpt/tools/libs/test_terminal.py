import pytest

from aurosmith.const import DATA_PATH, AUROSMITH_ROOT
from aurosmith.tools.libs.terminal import Terminal


@pytest.mark.asyncio
async def test_terminal():
    terminal = Terminal()

    await terminal.run_command(f"cd {AUROSMITH_ROOT}")
    output = await terminal.run_command("pwd")
    assert output.strip() == str(AUROSMITH_ROOT)

    # pwd now should be AUROSMITH_ROOT, cd data should land in DATA_PATH
    await terminal.run_command("cd data")
    output = await terminal.run_command("pwd")
    assert output.strip() == str(DATA_PATH)


if __name__ == "__main__":
    pytest.main([__file__, "-s"])
