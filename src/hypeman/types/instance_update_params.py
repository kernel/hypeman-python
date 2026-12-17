# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union
from datetime import datetime
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo
from .health_check_param import HealthCheckParam
from .restart_policy_param import RestartPolicyParam
from .auto_standby_policy_param import AutoStandbyPolicyParam

__all__ = ["InstanceUpdateParams", "Network"]


class InstanceUpdateParams(TypedDict, total=False):
    auto_standby: AutoStandbyPolicyParam
    """Fields to change on the auto-standby policy.

    Omitted fields keep their current value, and an empty list clears that list. A
    disabled policy keeps its idle timeout and ignore lists, so re-enabling it only
    needs `enabled: true`.
    """

    env: Dict[str, str]
    """
    Environment variables to update (merged with existing). Only keys referenced by
    the instance's existing credential `source.env` bindings are accepted. Use this
    to rotate real credential values without restarting the VM.
    """

    expires_at: Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]
    """Absolute expiration time.

    Must be in the future and is mutually exclusive with ttl.
    """

    health_check: HealthCheckParam
    """Workload health check policy.

    Health is reported separately from instance lifecycle state.
    """

    network: Network
    """Network bandwidth limits to update.

    Omitted fields keep their current value, and values must be greater than zero.
    Running, initializing and paused instances are reshaped immediately; stopped and
    standby instances apply the new limits on their next start or restore. Other
    states return 409, as does an increase the host's network capacity can't admit.
    """

    restart_policy: RestartPolicyParam
    """Whole-instance restart supervision policy."""

    ttl: str
    """Relative lifetime from when this update is committed, in Go duration format.

    Use "0s" to disable automatic expiration. Mutually exclusive with expires_at.
    """


class Network(TypedDict, total=False):
    """Network bandwidth limits to update.

    Omitted fields keep their current value,
    and values must be greater than zero. Running, initializing and paused
    instances are reshaped immediately; stopped and standby instances apply the
    new limits on their next start or restore. Other states return 409, as does
    an increase the host's network capacity can't admit.
    """

    bandwidth_download: str
    """Download bandwidth limit (external→VM, e.g., "1Gbps", "125MB/s")."""

    bandwidth_upload: str
    """Upload bandwidth limit (VM→external, e.g., "1Gbps", "125MB/s")."""
