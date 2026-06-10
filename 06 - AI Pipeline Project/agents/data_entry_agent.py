"""
AccuData AI Pipeline — data_entry_agent
See project plan for full specification.
"""
import anthropic
import json

client = anthropic.Anthropic()  # uses ANTHROPIC_API_KEY env var

def run(job_spec: dict) -> dict:
    """
    TODO: Implement data_entry_agent logic.
    Input:  job_spec dict
    Output: result dict
    """
    raise NotImplementedError("Implement data_entry_agent")
