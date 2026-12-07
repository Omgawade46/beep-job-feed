"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""
import json, re

CITY_ALIASES = {"bangalore": "Bengaluru", "gurgaon": "Gurugram", "delhi": "New Delhi", "navi mumbai": "Mumbai"}

def load(path="data/jobs.json"):
    with open(path) as f:
        return json.load(f)

def normalize_city(city):
    # Aliases are stored in lowercase, so "Bangalore" and "bangalore" share one key.
    c = city.strip().lower()
    return CITY_ALIASES.get(c, c.title())

def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    e = experience.lower()
    if "fresher" in e or "intern" in e:
        return 0
    nums = re.findall(r"\d+", e)
    # A range like "0-2 yrs" accepts the lower number, not the higher one.
    return min(int(n) for n in nums) if nums else None

def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1

def dedupe(jobs):
    """Remove the same post listed twice (same company + title + city)."""
    seen, out = set(), []
    for j in jobs:
        # Case and city aliases do not make a second job. The URL is ignored,
        # so tracking params such as ?utm_source=feed do not either.
        k = (
            j["company"].strip().casefold(),
            j["title"].strip().casefold(),
            normalize_city(j["city"]).casefold(),
        )
        if k not in seen:
            seen.add(k)
            out.append(j)
    return out

def _with_clean_city(jobs):
    return [dict(j, city=normalize_city(j["city"])) for j in jobs]

def fresher_feed(jobs):
    return _with_clean_city(j for j in dedupe(jobs) if is_fresher(j))

def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Filter a cleaned feed. Newest posted_on first.

    city and role_contains are optional. A blank value means "no filter".
    role_contains matches the title only. fresher_only keeps 0-1 year posts.
    """
    rows = dedupe(jobs)
    if fresher_only:
        rows = [j for j in rows if is_fresher(j)]
    rows = _with_clean_city(rows)
    if city is not None and str(city).strip():
        want = normalize_city(str(city)).casefold()
        rows = [j for j in rows if j["city"].casefold() == want]
    if role_contains is not None and str(role_contains).strip():
        needle = str(role_contains).strip().casefold()
        rows = [j for j in rows if needle in j["title"].casefold()]
    return sorted(rows, key=lambda j: j.get("posted_on") or "", reverse=True)
