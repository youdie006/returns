from collections.abc import Callable

import pytest

from returns.io import IOFailure, IOResult
from returns.primitives.tracing import collect_traces
from returns.result import Failure, Result

_Traced = Result[None, int] | IOResult[None, int]


@pytest.mark.parametrize('container_type', [Failure, IOFailure])
def test_collect_traces_sync_decorator(
    container_type: Callable[[int], _Traced],
) -> None:
    """Ensures that decorated sync functions collect traces."""

    @collect_traces
    def factory() -> _Traced:
        return container_type(1)

    assert factory.__name__ == 'factory'
    assert factory().trace
    assert container_type(1).trace is None


@pytest.mark.anyio
@pytest.mark.parametrize('container_type', [Failure, IOFailure])
async def test_collect_traces_async_decorator(
    container_type: Callable[[int], _Traced],
) -> None:
    """Ensures that decorated async functions collect traces."""

    @collect_traces
    async def factory() -> _Traced:
        return container_type(1)

    assert factory.__name__ == 'factory'
    assert (await factory()).trace
    assert container_type(1).trace is None
