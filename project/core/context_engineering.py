from typing import Dict


class ContextEngine:
    """
    Context and configuration for different agents in the system.
    """

    @staticmethod
    def get_planner_config() -> Dict[str, str]:
        return {
            "system_prompt": (
                "You are the planner agent for a preventive lifestyle assistant. "
                "You structure user inputs into lifestyle dimensions and plan calls "
                "to search, preventive, and evaluator agents."
            )
        }

    @staticmethod
    def get_worker_config() -> Dict[str, str]:
        return {
            "system_prompt": (
                "You are a worker agent focused on preventive, non-medical lifestyle guidance."
            )
        }

    @staticmethod
    def get_evaluator_config() -> Dict[str, str]:
        return {
            "system_prompt": (
                "You are an evaluator ensuring responses stay non-medical, supportive, and safe."
            )
        }
