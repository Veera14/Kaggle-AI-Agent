from dataclasses import dataclass, field
from typing import Any, Dict, Optional


@dataclass
class AgentMessage:
    sender: str
    receiver: str
    type: str
    payload: Dict[str, Any]
    trace_id: Optional[str] = None
    metadata: Dict[str, Any] = field(default_factory=dict)


def make_message(
    sender: str,
    receiver: str,
    message_type: str,
    payload: Dict[str, Any],
    trace_id: Optional[str] = None,
    metadata: Optional[Dict[str, Any]] = None,
) -> AgentMessage:
    """
    Helper to create an AgentMessage.
    """
    return AgentMessage(
        sender=sender,
        receiver=receiver,
        type=message_type,
        payload=payload,
        trace_id=trace_id,
        metadata=metadata or {},
    )
