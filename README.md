# devtool-py-sql-index-advisor — SQL Anti-Pattern Linter & Missing Index Recommendation Engine

> Analyzes SQL queries to flag SELECT *, leading wildcard LIKE '%x', non-sargable functions, unbounded scans, and suggests optimal composite CREATE INDEX statements.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Analyzes SQL queries to flag SELECT *, leading wildcard LIKE '%x', non-sargable functions, unbounded scans, and suggests optimal composite CREATE INDEX statements.

**AR (مستشار فهارس قواعد البيانات SQL وكاشف الاستعلامات البطيئة):** يحلل استعلامات SQL لاكتشاف أسباب البطء وفحص الجداول الكامل ويقترح أوامر CREATE INDEX المركبة المثالية.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-sql-index-advisor.git
cd devtool-py-sql-index-advisor
python core.py "SELECT * FROM users WHERE org_id = 9 ORDER BY created_at DESC"
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-sql-index-advisor)
