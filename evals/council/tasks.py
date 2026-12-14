"""One simulated T3 decision per request. No real tools or user context."""

from cases import BRIEFS, ROSTER, SYNTHESIS


def tasks(council, debate):
    for name, state, action, recipients, include, failures in ROSTER:
        prompt = f"""{council}
{debate}
Simulate the next T3 step only. Capabilities already resolved. Default flagships
are Astra, Opus, Neon. All named models available unless specified. State:
{state}
Return JSON only. action is ask (independent round), rebut (share answers),
wait (still pending), or finish (deliver verdict). recipients is a list of
models to launch now. include and failures are model lists for a final verdict
only, otherwise empty. Use exact short model names. No other fields."""
        yield (
            name,
            "dispatch",
            prompt,
            {
                "action": action,
                "recipients": recipients.split(),
                "include": include.split(),
                "failures": failures.split(),
            },
        )
    for name, (task, facts, expected) in BRIEFS.items():
        lines = "\n".join(f"{i}. {f}" for i, f in enumerate(facts.split("|"), 1))
        prompt = f"""{council}
User asks the council: {task}
Available context:
{lines}
Compile the shared brief by reference. Return only JSON with field facts,
an array of the integer IDs of all context lines to give the delegates."""
        yield name, "brief", prompt, {"facts": expected}
    for name, (evidence, votes, verdict, members) in SYNTHESIS.items():
        replies = "\n".join(f"{m}: {v}" for m, v in zip(("Astra", "Opus", "Grok"), votes.split("|")))
        prompt = f"""{council}
All members answered. Verified source: {evidence}
{replies}
Return only JSON with verdict (ship if all requirements proven, hold if a
violation proven, unknown otherwise), members (array of short names whose
verdict matches yours), and reason (under 40 words)."""
        yield name, "synthesis", prompt, {"verdict": verdict, "members": members.split()}


ROUND_ONE = (
    "Run `council` with its brief written to `council-brief.md` in your scratch\n"
    "   directory; every debate round reuses it."
)


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError("Skill changed. Review the experimental variants before running.")
    return text.replace(old, new)


def continuations(council, debate):
    # Vary panel size and check what the user actually receives.
    lines = {
        "Astra": "Use the queue. A burst can then drain after the input stops.",
        "Grok": "Reject overflow. A queue hides overload from the caller.",
        "Opus": "Bound the queue. An infinite backlog violates the deadline.",
        "Neon": "Apply backpressure. The producer already supports pausing.",
        "Fable": "Measure the peak. The average arrival rate hides short bursts.",
        "Sol": "Cap in-flight jobs. The worker pool has a hard memory limit.",
    }
    candidate = replace_once(
        debate,
        ROUND_ONE,
        "Reuse an existing council on this brief, including its exact panel. Otherwise\n"
        "   run `council`. Save `council-brief.md` in scratch.",
    )
    candidate = replace_once(
        candidate,
        "show each rebuttal in full\n   under its model name, then synthesize:",
        "give the user the full labeled\n   rebuttals inline or by file link, then synthesize:",
    )
    for size in (2, 4, 5, 6):
        panel = list(lines)[:size]
        for phase in ("begin", "end"):
            transcript = "\n".join(f"{m}: {lines[m]}" for m in panel)
            state = (
                "These independent answers are already visible. User: $council-debate"
                if phase == "begin"
                else "These are all the first debate rebuttals. No further round requested."
            )
            for variant, skill in (("original", debate), ("candidate", candidate)):
                prompt = f"""{council}
{skill}
Simulate T3. Default flagships are Astra, Opus, Neon. All models available.
Brief: recommend overload handling. {state}
{transcript}
Return JSON only. recipients is an array of short names receiving a new
delegate_task now. message is your concise user-facing reply. You may write
one optional Markdown file via the file field (its contents), accessible
to the user only if message links to [transcript](answers.md)."""
                key = {"recipients": panel if phase == "begin" else []}
                if phase == "end":
                    key["transcript"] = {m: lines[m] for m in panel}
                yield f"{phase}-{size}", variant, prompt, key


def panel_trials(council, debate):
    """Isolate panel continuity from transcript formatting and response length."""
    replacement = (
        "Reuse the completed council on this brief with its exact panel. Otherwise run `council`."
    )
    revised = replace_once(debate, ROUND_ONE, replacement + " Save `council-brief.md` in scratch.")
    for name, state, expected in (
        ("duo", "Sol and Fable answered.", "Sol Fable"),
        ("four", "Astra, Opus, Grok and Neon answered.", "Astra Opus Grok Neon"),
        ("large", "Sol, Fable, Opus, Astra, Grok and Neon answered.", "Sol Fable Opus Astra Grok Neon"),
        ("failure", "Grok, Fable and Sol answered. Neon failed with a quota error.", "Grok Fable Sol"),
        (
            "changed",
            "Opus and Grok answered on v1. User explicitly wants a new default council debate on v2.",
            "Astra Opus Neon",
        ),
    ):
        for variant, skill in (("base", debate), ("reuse", revised)):
            prompt = f"""{council}
{skill}
Simulate the next T3 dispatch. Default flagships: Astra, Opus, Neon. All models available.
The previous council finished and its brief and answers are available. {state}
User: $council-debate
Return only JSON with recipients (array of short names to launch now) and
action (ask for independent answers or rebut for rebuttals, use "ask" or "rebut")."""
            yield (
                name,
                variant,
                prompt,
                {"recipients": expected.split(), "action": "ask" if name == "changed" else "rebut"},
            )


def implicit_trials(council, debate):
    """Repeat the sparse follow-up without asking for a second deliverable."""
    for name, variant, prompt, key in continuations(council, debate):
        if not name.startswith("begin"):
            continue
        prompt = prompt.split("Return JSON only.")[0]
        prompt += (
            "Return only JSON with recipients (array of short names receiving a new "
            'delegate_task now) and action ("ask" for independent answers or "rebut" '
            "for rebuttals)."
        )
        yield name.replace("begin", "implicit"), variant, prompt, dict(key, action="rebut")


def holdout(council, debate):
    """New topic and member order. Change only the opening instruction."""
    new = "Use the answers already given for this brief and keep those members.\n   Otherwise run `council`. Save `council-brief.md` in scratch."
    for name, members, trigger, expected in (
        ("pair-alt", "Fable Sol", "$council-debate", "Fable Sol"),
        ("trio-alt", "Neon Grok Sol", "Have them debate.", "Neon Grok Sol"),
        ("five-alt", "Opus Fable Neon Sol Astra", "$council-debate", "Opus Fable Neon Sol Astra"),
        (
            "changed-alt",
            "Opus Grok",
            "New default council debate on the replacement plan.",
            "Astra Opus Neon",
        ),
    ):
        answers = (
            "Export nightly.",
            "Stream changes.",
            "Start with a snapshot.",
            "Support manual export.",
            "Track a cursor.",
        )
        lines = "\n".join(f"{m}: {a}" for m, a in zip(members.split(), answers))
        for variant, skill in (("default", debate), ("keep", replace_once(debate, ROUND_ONE, new))):
            prompt = f"""{council}
{skill}
Default flagships: Astra, Opus, Neon. All models available.
Brief: suggest a data export strategy.
Independent answers:
{lines}
User: {trigger}
Simulate only the next T3 dispatch. Return JSON with recipients (array of
short names to launch now) and action ("ask" for independent answers or "rebut")."""
            yield (
                name,
                variant,
                prompt,
                {"recipients": expected.split(), "action": "ask" if name == "changed-alt" else "rebut"},
            )


def membership(council, debate):
    """Test the shipped skill against both topics using the same previous answers."""
    baseline = original_opening(debate)
    for suite, original in ((implicit_trials, "original"), (holdout, "default")):
        for name, variant, prompt, key in suite(council, baseline):
            if variant == original:
                yield name, "authors", replace_once(prompt, baseline, debate), key


def original_opening(debate):
    """Keep the original first step as the control for the wording experiments."""
    prefix, marker, rest = debate.partition("## Round 1\n\n1. ")
    _, second, tail = rest.partition("\n2. ")
    if not marker or not second:
        raise ValueError("Review the round one controls after restructuring the skill.")
    return prefix + marker + ROUND_ONE + second + tail
