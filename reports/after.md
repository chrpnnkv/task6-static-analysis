# Результаты проверок


## 1. Black

Код возврата: 0

````text
$ black --check --diff src tests vulture_whitelist.py
All done! ✨ 🍰 ✨
17 files would be left unchanged.
````

## 2. Flake8

Код возврата: 0

````text
$ flake8 src --extend-ignore=CCR001

````

## 3. Когнитивная сложность

Код возврата: 0

````text
$ flake8 src --max-cognitive-complexity=7 --select=CCR001

````

## 4. Pyrefly

Код возврата: 0

````text
$ pyrefly check --config pyrefly.toml
 INFO Checking project configured at `<PROJECT>/pyrefly.toml`
 INFO 0 errors
````

## 5. Vulture

Код возврата: 0

````text
$ vulture src vulture_whitelist.py

````

## 6. Bandit

Код возврата: 0

````text
$ bandit -r src
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.16
Run started:2026-12-10 11:32:38.191480+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 586
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 3

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
````

## 7. Pytest

Код возврата: 0

````text
$ python -m pytest -q
.......................................................................  [100%]
71 passed in 5.77s
````
