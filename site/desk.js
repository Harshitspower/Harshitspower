const byId = (id) => document.getElementById(id);
const amount = new Intl.NumberFormat("en-IN", {
  style: "currency",
  currency: "INR",
  maximumFractionDigits: 2,
  minimumFractionDigits: 0,
});
const sourceNames = {
  financials: "Financial statements",
  board: "Board’s Report",
  auditor: "Auditor’s Report",
};
let snapshot,
  current = "daily";

function render() {
  const data = snapshot.cases[current];
  const fact = data.findings.find((f) => f.period === byId("period").value);
  const values = fact.evidence.map((e) => Number(e.amount_in_rupees));
  byId("difference").textContent = amount.format(
    Math.max(...values) - Math.min(...values),
  );
  byId("case-id").textContent =
    current === "daily"
      ? "Daily case · " + snapshot.day
      : "Flagship case · Example Manufacturing";
  const discrepancy = fact.status === "discrepancy";
  byId("status").textContent = discrepancy
    ? "Discrepancy found"
    : "Figures agree";
  byId("status").classList.toggle("diff", discrepancy);
  byId("json").href = "./" + current + "/findings.json";
  const rows = fact.evidence.map((e) => {
    const row = document.createElement("tr");
    const link = document.createElement("a");
    link.href =
      "./" + current + "/" + encodeURIComponent(data.documents[e.source]);
    link.textContent = sourceNames[e.source];
    link.download = data.documents[e.source];
    row.insertCell().append(link);
    for (const value of [
      e.reported + " " + e.unit,
      amount.format(Number(e.amount_in_rupees)),
      e.location,
    ])
      row.insertCell().textContent = value;
    return row;
  });
  byId("evidence").replaceChildren(...rows);
}

function selectCase(key) {
  current = key;
  for (const id of ["daily", "flagship"])
    byId(id).setAttribute("aria-pressed", String(id === key));
  const period = byId("period"),
    previous = period.value;
  period.replaceChildren(
    ...snapshot.cases[key].findings
      .map((f) => f.period)
      .sort()
      .reverse()
      .map((p) => new Option(p, p)),
  );
  if ([...period.options].some((option) => option.value === previous))
    period.value = previous;
  render();
}

async function start() {
  const response = await fetch("./snapshot.json", { cache: "no-cache" });
  if (!response.ok) throw Error("snapshot unavailable");
  snapshot = await response.json();
  for (const id of ["daily", "flagship"])
    byId(id).addEventListener("click", () => selectCase(id));
  byId("period").addEventListener("change", render);
  selectCase(current);
  const date = new Date(snapshot.verified);
  const checked = new Intl.DateTimeFormat("en-IN", {
    dateStyle: "medium",
    timeStyle: "short",
    timeZone: "Asia/Kolkata",
  }).format(date);
  const stale = Date.now() - date.getTime() > 36 * 3600 * 1000;
  byId("verified").textContent =
    "Last successful verification · " +
    checked +
    " IST" +
    (stale ? " · Overdue for refresh" : "");
  if (/^\d+$/.test(snapshot.run)) byId("run").href += "/runs/" + snapshot.run;
  for (const project of snapshot.projects) {
    const li = document.createElement("li"),
      link = document.createElement("a"),
      rev = document.createElement("small");
    link.href =
      "https://github.com/Harshitspower/" +
      encodeURIComponent(project.slug) +
      "/tree/" +
      project.sha;
    link.textContent = project.name;
    rev.textContent = "Passed · " + project.sha.slice(0, 7);
    li.append(link, rev);
    byId("projects").append(li);
  }
  byId("desk").hidden = false;
  byId("load").hidden = true;
}
start().catch(() => {
  byId("load").textContent =
    "The evidence could not be loaded. Refresh the page to retry.";
});
