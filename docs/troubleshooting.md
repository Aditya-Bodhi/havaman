# Troubleshooting

Problems hit while building Havaman, and how they were fixed.

## Scheduled task does not run

**Symptom:** `pipeline.log` stops growing, and `Get-ScheduledTaskInfo -TaskName "Havaman Pipeline"` shows a `LastTaskResult` other than `0`.

| Result code | Meaning | Fix |
|---|---|---|
| `2147942402` | File not found. The path to `run_pipeline.bat` contains spaces and was not quoted. | Recreate the task action with the full path, e.g. `New-ScheduledTaskAction -Execute "C:\path with spaces\run_pipeline.bat"` |
| `-2147020576` / `2147946720` | Windows refused to start the task. Often a power setting, or the task was triggered while the machine was asleep or locked. | Allow starting on battery and run missed runs: `New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable` |

To test a fix without waiting for the next hour:

```
Start-ScheduledTask -TaskName "Havaman Pipeline"
Get-Content pipeline.log -Tail 3
```

The task only runs while the computer is on, awake and logged in. Missed readings cannot be recovered, because the API only returns the current reading.

## `git push` says "repository not found"

The repository exists, but the terminal was signed in to a different GitHub account (an old login saved in Windows Credential Manager). GitHub reports private repositories as "not found" to accounts that cannot see them.

**Fix:** open Windows Credential Manager, remove the `git:https://github.com` entry for the wrong account, and push again to sign in with the correct one.

## Row count in pgAdmin is much higher than the real count

The `id` column is a `SERIAL`. Every skipped duplicate insert (`ON CONFLICT DO NOTHING`) still uses up an id number, so the highest `id` grows faster than the number of rows. This is harmless.

**Check the real count:**

```sql
SELECT COUNT(*) AS real_rows, MAX(id) AS highest_id FROM weather_observations;
```

## Commands fail with "not recognized"

- `Get-ScheduledTaskInfo` and similar commands work only in PowerShell, not Command Prompt.
- Python packages are missing or the wrong Python runs: activate the virtual environment first with `venv\Scripts\activate`. `(venv)` should appear at the start of the prompt.

## Tests cannot import project code

`pytest.ini` sets `pythonpath = src`. Run `pytest` from the project root so the file is found.

## Streamlit asks for an email on first run

Press Enter to skip. It is optional.

## Scheduled run fails with `ReadTimeout`

**Symptom:** `Get-ScheduledTaskInfo -TaskName "Havaman Pipeline"` shows `LastTaskResult : 1`, and the end of `pipeline.log` shows:

```
requests.exceptions.ReadTimeout: HTTPSConnectionPool(host='api.open-meteo.com', port=443): Read timed out. (read timeout=10)
```

**Cause:** the Open-Meteo API did not answer within the 10-second timeout. This is usually a slow network or a briefly overloaded API, not a bug. Before the fix, one slow response stopped the whole run, so that hour's readings were lost.

**Fix:** `fetch_city` in `src/ingestion/fetch_weather.py` now retries up to 3 times, waiting 2 seconds and then 4 seconds between attempts. If all attempts fail, the error is raised as before, so a real outage still shows up in the log. Retries appear in the log as lines like `Thane: attempt 1 failed (ReadTimeout), retrying in 2s`.

**Note:** `pipeline.log` is only written by runs started through `run_pipeline.bat` (the scheduled task). Manual `python src/run_pipeline.py` runs print to the terminal and are not logged.