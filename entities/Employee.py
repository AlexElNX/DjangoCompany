from dataclasses import dataclass

@dataclass
class Employee:
    name: str
    role: str
    description: str
    group: str  # "exec" or "division"

    @property
    def is_exec(self) -> bool:
        return self.group == "exec"