"""
AccuData AI Pipeline — router
See project plan for full specification.
"""
import anthropic
import json

client = anthropic.Anthropic()  # uses ANTHROPIC_API_KEY env var

def run(job_spec: dict) -> dict:
    """
    TODO: Implement router logic.
    Input:  job_spec dict
    Output: result dict
    """
    raise NotImplementedError("Implement router")
