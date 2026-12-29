"""The common format for a job, whatever source it comes from."""

from dataclasses import dataclass


@dataclass
class Job:
    source: str
    title: str
    company: str
    location: str
    date: str
    url: str
    description: str