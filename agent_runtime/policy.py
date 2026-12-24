from dataclasses import dataclass, field


@dataclass
class Policy:
    allowed_tools: set[str] = field(default_factory=set)
    max_tool_calls: int = 15
    max_depth: int = 4
    timeout_seconds: int = 15
    allowed_repos: set[str] = field(default_factory=set)
