min_years kept the last number in a range, so "0-2 yrs" and "1-3 years" were not treated as fresher posts.
normalize_city matched aliases with the original spelling, so "Bangalore" never became Bengaluru.
dedupe compared company, title, and city with case, so the same post was kept twice.
Those three helpers now use the lowest year, a lowercased alias lookup, and a case-insensitive company + title + city key.
The URL is not part of that key, so tracking parameters such as utm_source do not create a second copy.
search() filters that cleaned list by city and title, keeps freshers by default, and sorts newest posted_on first.
GET /jobs maps q to role_contains. Netlify serves files only, so the page there reads jobs.json and filters it in the browser.
Tests were not edited. No database and no extra endpoints were added.
