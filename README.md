# RestoreProof
Can payroll reopen by 1 PM after a 9 AM outage? A browser-based recovery exercise for infrastructure teams. Explore four scenarios with the same successful backup history. No login, build step or AI account is required.

## Run
Open index.html locally in Chrome or Edge. For a public demo serve index.html as a static page. Keep the optional Python bridge local. Print / Save PDF opens the browser print dialog.

## Two-minute exercise
1. Local disk restores 900 GB at 150 MB/s in 100 minutes. Add 20 minutes for identity services and 30 minutes for validation. Payroll finishes at 11:30.
2. Choose Storage lost. Off-site retrieval adds 60 minutes and transfer drops to 50 MB/s. Finish at 15:50.
3. Faster fallback changes the rate to 125 MB/s. Finish at 12:50. Try 115 and 116 MB/s. The first misses by a minute and the second just fits.
4. Choose Failed for the last drill. A fast estimate still carries a warning. Choose No usable copy to suppress timing entirely.
5. Import jobs.csv and summary.html. Check that status counts change independently from the timing estimate.

## Inputs and limits
Synthetic service model with fixed sequential dependencies. Transfer time in minutes is ceil(GB × 1000 / MB/s / 60). No retries, contention, incremental chains, concurrency or integrity checks. Days after the incident appear as +1d etc. Changing available copy retains the editable assumptions. Scenario buttons reset inputs and retain job counts. No restore, vendor login or live infrastructure access occurs. Verify all assumptions with an isolated restore drill.

Only use trusted, permitted exports. UTF-8 up to 5 MB. CSV expects comma-separated job rows with Status, Result, Last Result or Job Status. Success, Succeeded, Passed and Completed count as passes. Unrecognized values count as other. For Veeam, use a matching one-row-per-job CSV. Native Veeam reports have not been validated. Commvault HTML expects one All row in a Backup Job Summary table with the columns in summary.html. Running, delayed and no-run jobs share one display bucket. Client rows are ignored to avoid counting totals twice. Only job counts are kept in app memory. Reload to reset.

## Optional AI review
Open AI review and inspect the brief before sharing with any approved assistant. It contains aggregate counts, timings and scenario inputs. The assistant cannot change the calculations. Never share sensitive information.
For local use with a trusted OpenAI-compatible HTTPS chat completions endpoint, set CHAT_URL (complete endpoint), CHAT_MODEL and CHAT_KEY as process environment variables. Run python server.py with Python 3.10+ and open http://127.0.0.1:8787/ . Only the explicit send button sends the brief via the loopback bridge. Never expose this bridge to a network or commit credentials. Provider compatibility must be checked before use. No live Irys integration is claimed.

## Tests and contributions
Python 3.10+, pip install playwright, then python -m playwright install chromium and python check.py. Optionally set CHROME_PATH to a Chromium executable. Run python check_bridge.py with port 8787 free for a mocked provider test. Include fictional examples and expected results with changes. No customer logs in issues or pull requests.
## License
MIT. See LICENSE.

## Stress test and feedback
Compare the active plan with a 20% slower transfer (rounded down to whole MB/s) and an additional 30-minute wait. The two stresses are independent. Select Faster fallback, then apply the slowdown. Recovery takes 260 minutes and misses the four-hour deadline by 20 minutes. Share synthetic observations via the public issue link. Avoid identifying data and confidential reports.

## AI benchmark
The six-case exercise exports a synthetic prompt for Irys Web or another assistant. Paste the unedited JSON response to compare total minutes and status with a fixed answer key. Record the tool, date, raw reply and exact-match count. Results from pasted replies are self-reported. Passing automated tests validates the scoring code only.
