# Project log · RheinWerk, Part 5

My section follows the integrity checks and leads into the historical report. The question for slides 9–10 is whether it is worth keeping a separate five-row station summary when the source already has each operation.

The detail that matters to me is the 226 at machining. Those parts were still waiting at cutoff. They belong in the average wait, along with the parts that had already started. Dropping rows with a missing start time would make the queue look better than it was. The portfolio check uses the shift cutoff for those rows and compares every column of the live and copied results. The machining average is 84.59 minutes either way. [Comparison and plans](../Module07/station-results.txt)

For a supervisor opening the report once, the live query already takes about a millisecond on the test host. The five-row copy helps with repeated reads, but someone has to refresh it when the source changes. The test includes that refresh cost. This is what I would explain if asked why the normalized records should stay authoritative.

The team lists me for slides 9–10. This entry covers the portfolio comparison prepared with AI assistance and checked against the team’s published output. Presentation, peer confirmation and any feedback from the fair belong in a later entry. [Team assignment](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/PROJECT-HUB.md) · [Team baseline](https://github.com/rheinwerk-dbs-team/rheinwerk-final-project/blob/main/docs/expected-report-pilot-01.txt)
