from jobfeed.feed import load, search, min_years

jobs = load()


def test_search_by_city():
    results = search(jobs, city="Pune")
    assert results
    assert all(j["city"] == "Pune" for j in results)


def test_search_by_role():
    results = search(jobs, role_contains="analyst")
    assert results
    assert all("analyst" in j["title"].lower() for j in results)


def test_case_insensitive_search():
    assert search(jobs, city="Pune", role_contains="Analyst") == \
           search(jobs, city="pune", role_contains="analyst")


def test_city_alias():
    assert search(jobs, city="Bangalore") == \
           search(jobs, city="Bengaluru")


def test_newest_first():
    results = search(jobs)
    dates = [j["posted_on"] for j in results]
    assert dates == sorted(dates, reverse=True)


def test_no_matching_jobs():
    assert search(jobs, city="xyz") == []


def test_fresher_filter():
    results = search(jobs, fresher_only=True)
    assert all(
        min_years(j["experience"]) is not None
        and min_years(j["experience"]) <= 1
        for j in results
    )


def test_all_experience_levels():
    results = search(jobs, fresher_only=False)
    assert any(
        (min_years(j["experience"]) or 0) > 1
        for j in results
    )
    