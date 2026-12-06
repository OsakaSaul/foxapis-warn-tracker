# foxapis-warn-tracker

A one-file Python command line tool that lists recent US layoff (WARN) notices for one state, prints them, and can save them to CSV. It uses the [FoxAPIs](https://foxapis.com?ref=starter-warn-tracker) API. Standard library only.

## What it prints

Real output from a run on 2 December 2026 (`--state CA --days 30`, first five of ten rows):

```
2026-11-30  Step Up on Second Street, Inc. (San Bernardino, CA)  58 workers  layoff  effective 2027-01-31
2026-11-30  Psychemedics Corporation (Culver City, CA)  60 workers  closure  effective 2027-01-29
2026-11-25  DesigneRx Pharmaceuticals, Inc. (Vacaville, CA)  15 workers  closure  effective 2027-01-26
2026-11-23  CALINC Services, Inc. (Vacaville, CA)  137 workers  layoff  effective 2027-01-25
2026-11-23  CANUS Services LLC (Laguna Niguel, CA)  326 workers  layoff  effective 2027-01-25
```

The CSV has these columns: `date, company, city, state, employees, type, permanence, effective_date, industry_as_filed, source_url` (the link to the notice on the state's own site).

## Install and run

```bash
curl -O https://raw.githubusercontent.com/OsakaSaul/foxapis-warn-tracker/main/warn_tracker.py
export FOXAPIS_KEY=fxp_...            # Windows PowerShell: $env:FOXAPIS_KEY = "fxp_..."
python warn_tracker.py --state CA --days 30 --csv ca-warn.csv
```

A key starts with `fxp_`. Create one, no card, at <https://foxapis.com/trial?ref=starter-warn-tracker>. The key is read from the environment and is never written anywhere. Do not commit it.

Options: `--state` (two letters), `--days`, `--limit` (rows, default 10), `--min-employees`, `--csv FILE`.

## Good to know

- These are counts of notices, not of companies, and not a national total. A company can file several notices.
- Each call is charged in credits (what a call costs: <https://foxapis.com/pricing?ref=starter-warn-tracker>); a call that returns nothing is not charged.
- If Python reports an expired certificate on your machine, `pip install certifi`: the tool uses it when it is installed.
- Status codes and when a call is charged: <https://foxapis.com/docs/errors-and-limits?ref=starter-warn-tracker>

## License

MIT. Data from [FoxAPIs](https://foxapis.com?ref=starter-warn-tracker), read from each state's own public WARN list; this project is not affiliated with any state agency.

---

Part of the Fox family, made by one developer: [FoxAPIs](https://foxapis.com), [FoxPlug](https://foxplug.com), [GetFoxChat](https://getfoxchat.com) and [MentionFox](https://mentionfox.com). Every product is listed at https://github.com/OsakaSaul/OsakaSaul .
