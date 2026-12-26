"""Because the job only talks to ports, we can crash it without touching its code."""
from dataclasses import replace


class Crash(Exception):
    pass


class CrashBefore:
    """Behaves like the real adapter, but dies when one method is called."""

    def __init__(self, adapter, method):
        self._adapter, self._method = adapter, method

    def __getattr__(self, name):
        if name == self._method:
            return self._die
        return getattr(self._adapter, name)

    def _die(self, *args):
        raise Crash


def dies_before_saving_the_statement(job):
    return replace(job, statements=CrashBefore(job.statements, "add"))


def dies_before_ticking(job):
    return replace(job, purchases=CrashBefore(job.purchases, "tick_as_billed"))
