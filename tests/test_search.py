from jobfeed.feed import load, search


SAMPLE = [
    {"id": "1", "title": "Data Analyst", "company": "Acme", "city": "bangalore", "experience": "0-2 yrs", "posted_on": "2026-11-10"},
    {"id": "2", "title": "Senior Data Analyst", "company": "Beta", "city": "Bengaluru", "experience": "3-5 years", "posted_on": "2026-11-25"},
    {"id": "3", "title": "BUSINESS ANALYST", "company": "Gamma", "city": "Bengaluru", "experience": "Fresher", "posted_on": "2026-11-20"},
    {"id": "4", "title": "Frontend Developer", "company": "Delta", "city": "Pune", "experience": "1-3 years", "posted_on": "2026-11-22"},
    {"id": "5", "title": "Data Analyst", "company": "Acme", "city": "Bengaluru", "experience": "0-2 yrs", "posted_on": "2026-11-10", "url": "https://x/1?utm_source=feed"},
]


def test_search_city_alias_role_and_sort_order():
    res = search(SAMPLE, city="bangalore", role_contains="analyst")
    assert [j["id"] for j in res] == ["3", "1"]
    assert all(j["city"] == "Bengaluru" for j in res)


def test_search_fresher_only_false_includes_experienced():
    res = search(SAMPLE, city="Bengaluru", role_contains="analyst", fresher_only=False)
    assert [j["id"] for j in res] == ["2", "3", "1"]


def test_search_blank_filters_act_as_no_filter():
    res = search(SAMPLE, city="  ", role_contains="")
    assert [j["id"] for j in res] == ["4", "3", "1"]


def test_search_real_dataset_sorted_newest_first():
    res = search(load(), city="Pune", role_contains="analyst")
    assert len(res) > 0
    assert all(j["city"] == "Pune" for j in res)
    assert all("analyst" in j["title"].lower() for j in res)
    dates = [j["posted_on"] for j in res]
    assert dates == sorted(dates, reverse=True)
