# Daily portfolio maintainer

GitHub Actions schedules a hosted runner at **08:17 India time** each day. You can also run **Portfolio verification and Pages** manually from the Actions tab. The workflow checks out four named public projects with read-only access, runs their test suites and examples, and records the exact Git revisions. It generates two three-document cases and checks the extracted INR values against the independently calculated inputs before publishing them.

The flagship case stays stable for client presentations. The daily case uses the India calendar date as a reproducible seed. Its fictional amounts change and the three documents can agree or disagree. The runner deploys the resulting static files to GitHub Pages. The website includes the time of the last successful verification, the run log, source revisions, generated documents and JSON findings.

A failed build or deployment leaves the previous successful page available. The workflow opens a maintenance issue and closes the bot's issue after a successful recovery. The maintenance job needs issue write permission, and only the deployment job gets Pages write permission. No model key, production database or laptop session is required.

A separate [hosted publisher](https://github.com/Harshitspower/ai-engineering-labs) maintains code and executable examples in the four projects. It also releases new standalone tools in the labs repository. Each published change is tested on a read-only runner before a repository-scoped job commits it.

For a local build, clone the four featured repositories into one parent directory. Install the CompanyAI example's requirements, ensure Node.js is available, and run `python agent/build.py --sources /path/to/repos --out _site` from this repository. Serve the output with `python -m http.server 8000 --directory _site`.

GitHub can delay scheduled runs and can disable public-repository schedules after 60 days without repository activity. Check the latest successful run and the date on the page. [GitHub schedule documentation](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
