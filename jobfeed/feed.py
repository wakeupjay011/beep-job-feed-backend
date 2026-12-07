"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())


def min_years(experience):
    """Return the minimum experience required."""
    e = experience.lower()

    if "fresher" in e or "intern" in e:
        return 0

    nums = re.findall(r"\d+", e)
    return min(map(int, nums)) if nums else None


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Remove duplicates regardless of case or URL tracking parameters."""
    seen = set()
    out = []

    for j in jobs:
        url = j.get("url", "")
        url = url.split("?")[0].split("#")[0].rstrip("/")

        key = (
            j["company"].strip().lower(),
            j["title"].strip().lower(),
            normalize_city(j["city"]).lower(),
            url.lower()
        )

        if key not in seen:
            seen.add(key)
            out.append(j)

    return out


def fresher_feed(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in dedupe(jobs) if is_fresher(j)]

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter jobs by city and role, sorted newest first."""

    results = fresher_feed(jobs) if fresher_only else [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
    ]

    if city:
        target_city = normalize_city(city).lower()
        results = [
            j for j in results
            if j["city"].lower() == target_city
        ]

    if role_contains:
        query = role_contains.strip().lower()
        results = [
            j for j in results
            if query in j["title"].lower()
        ]

    return sorted(
        results,
        key=lambda j: j.get("posted_on", ""),
        reverse=True
    )
