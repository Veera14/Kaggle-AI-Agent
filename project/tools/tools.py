from typing import Any, Dict, List
import re
import statistics


def parse_lifestyle_input(text: str) -> Dict[str, Any]:
    """
    Very lightweight parser that extracts simple lifestyle signals from text.
    This is intentionally simple and non-medical.
    """
    lower = text.lower()

    # Extract a rough notion of sleep hours if present
    sleep_hours = None
    sleep_match = re.search(r"(\d+)\s*(?:hours|hour|hrs|hr)\b", lower)
    if sleep_match:
        try:
            sleep_hours = int(sleep_match.group(1))
        except ValueError:
            sleep_hours = None

    # Simple diet quality heuristic
    diet_quality = "mixed"
    if "fast food" in lower or "junk" in lower or "fried" in lower:
        diet_quality = "unhealthy"
    elif "salad" in lower or "vegetable" in lower or "fruit" in lower:
        diet_quality = "healthy"

    # Simple stress indicator
    stress_level = None
    if "stressed" in lower or "stress" in lower:
        # Optional numeric stress rating like "stress 4"
        stress_match = re.search(r"stress(?:ed)?\s*(\d+)", lower)
        if stress_match:
            try:
                stress_level = int(stress_match.group(1))
            except ValueError:
                stress_level = None
        else:
            stress_level = 3  # neutral default when "stress" is mentioned

    return {
        "raw_text": text,
        "sleep_hours": sleep_hours,
        "diet_quality": diet_quality,
        "stress_level": stress_level,
    }


def summarize_text(text: str, max_length: int = 200) -> str:
    """
    Very basic summarizer that truncates text for demo purposes.
    """
    if len(text) <= max_length:
        return text
    return text[: max_length - 3] + "..."


def search_guidelines(lifestyle_profile: Dict[str, Any]) -> Dict[str, str]:
    """
    Stub for a search worker using public health-style guidance.
    In a real system this would search sources like WHO/CDC/NIH.
    Here we keep it generic and non-medical.
    """
    guidelines: Dict[str, str] = {}

    guidelines["sleep"] = (
        "Many public health resources encourage adults to aim for about 7–9 hours of sleep "
        "when possible, with a consistent bedtime and wake time."
    )

    guidelines["diet"] = (
        "General nutrition guidance often highlights including a variety of fruits, vegetables, "
        "whole grains, and adequate water, while reducing highly processed foods and sugary drinks."
    )

    guidelines["stress"] = (
        "Wellness-oriented resources commonly recommend regular breaks, light movement, "
        "relaxation techniques, and staying connected with supportive people to help manage stress."
    )

    return guidelines


def calculate_sleep_trend(history: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Basic trend calculation for sleep from recent history.
    """
    sleep_values = [h["sleep_hours"] for h in history if h.get("sleep_hours") is not None]
    if len(sleep_values) < 2:
        return {"average_sleep": None, "trend": "insufficient_data"}

    avg_sleep = statistics.mean(sleep_values)
    trend = "stable"
    if len(sleep_values) >= 3:
        last_three = sleep_values[-3:]
        if last_three[0] > last_three[1] > last_three[2]:
            trend = "worsening"
        elif last_three[0] < last_three[1] < last_three[2]:
            trend = "improving"

    return {"average_sleep": avg_sleep, "trend": trend}


def generate_chart_config(history: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Build a simple chart configuration structure based on history.
    """
    points: List[Dict[str, Any]] = []
    for entry in history:
        points.append(
            {
                "timestamp": entry.get("timestamp"),
                "sleep_hours": entry.get("sleep_hours"),
            }
        )
    return {"type": "line", "series": points}


def safety_check_text(text: str) -> bool:
    """
    Check for phrases that might indicate medical claims.
    This is a simple heuristic safety layer.
    """
    lowered = text.lower()
    forbidden = [
        "diagnose",
        "diagnosis",
        "prescribe",
        "prescription",
        "medication",
        "treatment",
        "cure",
        "disease",
    ]
    return not any(word in lowered for word in forbidden)
