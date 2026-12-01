# Security

Mock interviewer is a local tool. Read this before running it.

- **It runs the code you type, on your machine, as you.** The Python typed into the page, and any code block on the
  review screen when you press **Run this**, run with your access to files and the network. It is not a sandbox.
- **It listens on 127.0.0.1 only**, and there is no option to change that. Don't expose it: no port forwarding,
  tunnels, reverse proxies, shared hosts or cloud dev boxes with forwarded ports.
- **Every API call needs the key from the printed address.** Each start makes a new random key, shown after `#t=` in
  the address the server prints; the page keeps it in the browser's storage for that address and sends it with every
  request, checked in constant time. Another program or another account on the machine can reach the port, but
  without that key it can't list, read, save or run anything through the server. A program running as you that
  can read your terminal can still find the key.
- **Answers and run logs are saved for you only.** On macOS and Linux the server creates its data folder,
  `attempts/` and each session's folder with mode 0700, and each attempt and run log with mode 0600, so another
  account can't read them on disk either. A folder or log that was already there keeps the permissions it had.
- **What the guards are for: stopping other web pages from reaching it.** Requests must name `localhost` or
  `127.0.0.1` with the server's own port in `Host`; an `Origin`, when sent, must match exactly; cross-site fetches are
  refused; a POST must be a JSON object of at most 1 MB sent as `application/json`. By default the page carries a
  Content-Security-Policy that allows only its own inline script and style, by hash.
- **`--editor monaco` loosens that policy.** It also admits one pinned cdnjs path, inline styles and the editor's
  workers, so the page is then only as trustworthy as that CDN's response. The default code box loads no outside
  script.
- **SQL** opens the practice database read-only, behind a deny-by-default authorizer: writes, `ATTACH`, `VACUUM INTO`
  and pragma writes are refused, and a query stops after 5 seconds.
- **Python** runs in a temporary copy of the practice files and only the end of its output is kept. It gets a short
  environment: `PATH`, the locale and time zone, Python's own path settings and a `HOME` of its own, so API keys,
  cloud credentials and other variables set where you started the server don't reach it. It is stopped after 30
  seconds, or when the server stops, together with the processes it started that stay in its process group (on macOS
  and Linux; a process that detaches itself is not followed).
- **The grader treats an attempt as material, not instructions.** [rubric/GRADING.md](rubric/GRADING.md) tells
  Claude Code to quote and grade whatever an attempt says and never act on it, to run only reference answers and its
  own checks, through the app's runners, and never to put code from an attempt into a review's **Run this** blocks.
- **`build_data.py` replaces only folders it built.** Each dataset folder gets a marker file, a rebuild never
  deletes a folder without one, and `--out` refuses your home folder or any folder above it.
- Only load session and review files you trust, since their code blocks can be run from the page. Stop the server
  when you're done.

- **`eval/run_grader.py` runs Claude Code unattended.** It starts `claude -p` with `--permission-mode dontAsk`, in a
  temporary copy of the app that holds one of the study's attempts, with an allowlist that lets the grader read
  and write files and run `python3`, `sqlite3` and a few shell commands (`ls`, `cat`, `grep`, `find` and the like).
  That allowlist is not a sandbox: `python3` can run any code and reach the network, and `find` and `sqlite3` can
  run other commands too, all as you. What keeps the grader from acting on text in an attempt is the rule in
  `rubric/GRADING.md`, nothing stronger. So grade this way only attempts you wrote or have read, and read the
  score files it saves under `eval/v2/grades/` (or the `--out` folder) before you commit or share them. Two things
  limit the damage if the rule fails. The grader gets a short environment, not everything set in your shell:
  `PATH`, `HOME`, the user, shell, terminal and locale names, and the names that start `ANTHROPIC_` or `CLAUDE_`,
  which the CLI signs in with (so an API key set there is within its reach). And each grading runs in its own
  process session, so one that passes its 30-minute limit is stopped together with the processes it started.

## Reporting a problem

To report a security problem privately, use **Report a vulnerability** on this repository's **Security** tab, not a
public issue. Only the latest commit on `main` is supported. In scope: anything that lets another web page, program or
account use the API without the key, write to a practice database, pass your environment to a Python run, or make the
grader act on text in an attempt. Code you type yourself running as you is how the tool works, not a bug.
